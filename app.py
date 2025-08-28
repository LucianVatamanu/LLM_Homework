import os
import openai
import oracledb
import streamlit as st
from gtts import gTTS
from io import BytesIO
from dotenv import load_dotenv
from chromadb import PersistentClient

# Load environment
load_dotenv()
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Oracle DB summary lookup + save query
def get_summary_by_title(title: str) -> str:
    try:
        conn = oracledb.connect(
            user=os.getenv("ORACLE_USER"),
            password=os.getenv("ORACLE_PASSWORD"),
            dsn=os.getenv("ORACLE_DSN")
        )
        cursor = conn.cursor()
        cursor.execute("SELECT summary FROM book_summaries WHERE LOWER(title) = LOWER(:title)", {"title": title})
        result = cursor.fetchone()
        summary = str(result[0]) if result else "Summary not found."
        cursor.close()
        conn.close()
        return summary
    except Exception as e:
        return f"Error: {e}"

def log_user_query(question: str, recommended_title: str):
    try:
        conn = oracledb.connect(
            user=os.getenv("ORACLE_USER"),
            password=os.getenv("ORACLE_PASSWORD"),
            dsn=os.getenv("ORACLE_DSN")
        )
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO user_queries (question, recommended_title) VALUES (:1, :2)",
            (question, recommended_title)
        )
        conn.commit()
        cursor.close()
        conn.close()
    except Exception as e:
        st.warning(f"Could not save query to DB: {e}")

def is_offensive_gpt(user_input: str) -> bool:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a content filter. Reply with 'yes' if the message contains offensive, vulgar, or disrespectful language. Otherwise, reply 'no'."},
            {"role": "user", "content": user_input}
        ]
    )
    return "yes" in response.choices[0].message.content.lower()

# Setup ChromaDB
chroma_client = PersistentClient(path="./chromadb_store")
collection = chroma_client.get_or_create_collection("books_rag")

# Streamlit UI
st.set_page_config(page_title="Smart Book Recommender", layout="centered")
st.title(" Smart Book Recommender")
st.write("Ask for a book recommendation by topic or interest.")

if "summary" not in st.session_state:
    st.session_state.summary = ""
if "first_title" not in st.session_state:
    st.session_state.first_title = ""
if "gpt_text" not in st.session_state:
    st.session_state.gpt_text = ""

user_input = st.text_input("Your question:")
submit = st.button(" Get Recommendation")

if submit and user_input:
    if is_offensive_gpt(user_input):
        st.warning(" Please use respectful language!")
        st.stop()

    try:
        embedding = client.embeddings.create(
            input=user_input,
            model="text-embedding-3-small"
        ).data[0].embedding

        results = collection.query(query_embeddings=[embedding], n_results=3)

        if not results["metadatas"][0]:
            st.warning("No recommendations found. Try a different topic.")
        else:
            top_titles = [meta["title"] for meta in results["metadatas"][0]]
            top_summaries = results["documents"][0]

            st.subheader(" Top 3 Recommendations:")
            for i, title in enumerate(top_titles):
                st.markdown(f"**{i+1}. {title}**")

            st.session_state.first_title = top_titles[0]
            log_user_query(user_input, st.session_state.first_title)

            st.session_state.summary = get_summary_by_title(st.session_state.first_title)

            chat_response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that recommends books and explains them."},
                    {"role": "user", "content": user_input},
                    {"role": "assistant", "content": f"I recommend the book '{st.session_state.first_title}'."},
                    {"role": "user", "content": f"Can you show me the full summary for '{st.session_state.first_title}'?"},
                    {"role": "function", "name": "get_summary_by_title", "content": st.session_state.summary}
                ]
            )

            st.session_state.gpt_text = chat_response.choices[0].message.content

            st.subheader(f" Summary for '{st.session_state.first_title}':")
            st.markdown(f"{st.session_state.summary}")
            st.subheader(" GPT adds:")
            st.markdown(st.session_state.gpt_text)

    except Exception as e:
        st.error(f" Error: {e}")

# TTS from GPT response
if st.session_state.gpt_text:
    if st.button(" Listen to GPT Response"):
        tts = gTTS(text=st.session_state.gpt_text)
        audio_data = BytesIO()
        tts.write_to_fp(audio_data)
        st.audio(audio_data.getvalue(), format="audio/mp3")