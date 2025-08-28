"""
Streamlit - Smart Book Recommender (varianta fara emoji-uri si fara diacritice, cu comentarii pentru juniori)

Ce face aplicatia, pe scurt:
1) Primeste o intrebare a utilizatorului (ex. "vreau o carte despre IA explicata").
2) Genereaza embedding pentru intrebare si cauta in Chroma (vector store) 3 recomandari.
3) Afiseaza titlurile recomandate si ia rezumatul complet din Oracle pentru primul titlu.
4) Genereaza un raspuns conversational (GPT) in care explica recomandarea.
5) (Optional) Reda audio (TTS) pe baza raspunsului GPT.

Note:
- Am eliminat toate emoji-urile din textul UI.
- Am unificat apelurile pe noul client OpenAI: `from openai import OpenAI`; `client = OpenAI()`.
- Folosim context managers (`with`) pentru conexiunea la DB, ca sa inchidem sigur resursele.
- Am adaugat un pre-filtru local simplu pentru limbaj ofensator, inainte sa apelam filtrarea GPT (reduce cost si latenta).
- Calea Chroma este luata din variabila de mediu `CHROMA_DIR` (cu fallback la `./chromadb_store`).
"""

import os
from openai import OpenAI
import oracledb
import streamlit as st
from gtts import gTTS
from io import BytesIO
from dotenv import load_dotenv
from chromadb import PersistentClient

# 1) Incarcam variabilele din .env (OPENAI_API_KEY, ORACLE_USER, etc.)
load_dotenv()

# 2) Initializam clientul OpenAI (noul SDK). Cheia este citita automat din env (OPENAI_API_KEY).
client = OpenAI()

# 3) Functii DB: lookup rezumat + log intrebari utilizator.
#    Observatie: folosim `with` ca sa inchidem conexiunea/cursorul corect, chiar daca apare o exceptie.

def get_summary_by_title(title: str) -> str:
    """
    Cauta rezumatul in tabela Oracle `book_summaries`, pe baza titlului (case-insensitive).
    Returneaza textul rezumatului sau un mesaj informativ daca nu exista.
    """
    try:
        dsn = os.getenv("ORACLE_DSN")
        user = os.getenv("ORACLE_USER")
        password = os.getenv("ORACLE_PASSWORD")
        with oracledb.connect(user=user, password=password, dsn=dsn) as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT summary
                    FROM book_summaries
                    WHERE LOWER(title) = LOWER(:title)
                    """,
                    {"title": title},
                )
                row = cursor.fetchone()
                if not row:
                    return "Summary not found."
                return str(row[0])
    except Exception as e:
        return f"Error while reading summary from DB: {e}"


def log_user_query(question: str, recommended_title: str) -> None:
    """
    Salveaza in tabela `user_queries` intrebarea utilizatorului si titlul recomandat (primul din top).
    """
    try:
        dsn = os.getenv("ORACLE_DSN")
        user = os.getenv("ORACLE_USER")
        password = os.getenv("ORACLE_PASSWORD")
        with oracledb.connect(user=user, password=password, dsn=dsn) as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO user_queries (question, recommended_title) VALUES (:1, :2)",
                    (question, recommended_title),
                )
            conn.commit()
    except Exception as e:
        st.warning(f"Could not save query to DB: {e}")


# 4) Moderation: pre-filtru local + filtru LLM.
LOCAL_BAD_WORDS = {
    "injuratura1", "injuratura2", "termen_vulgar_1", "termen_vulgar_2"
}

def is_offensive_local(text: str) -> bool:
    """
    Pre-filtru banal: daca vreun cuvant din lista LOCAL_BAD_WORDS apare in text (lowercased),
    consideram mesajul nepotrivit.
    """
    t = text.lower()
    return any(bad in t for bad in LOCAL_BAD_WORDS)


def is_offensive_gpt(user_input: str) -> bool:
    """
    Foloseste GPT ca filtru de continut pentru cazurile neclare.
    Ii cerem sa raspunda "yes" sau "no". Interpretam "yes" ca ofensator.
    """
    response = client.chat.completions.create(
        model=os.getenv("CHAT_MODEL", "gpt-4o-mini"),
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a content filter. Reply with 'yes' if the message contains "
                    "offensive, vulgar, or disrespectful language. Otherwise, reply 'no'."
                ),
            },
            {"role": "user", "content": user_input},
        ],
    )
    answer = (response.choices[0].message.content or "").strip().lower()
    return "yes" in answer


# 5) Setup ChromaDB (vector store). Calea poate fi configurata din .env (CHROMA_DIR).
CHROMA_DIR = os.getenv("CHROMA_DIR", "./chromadb_store")
chroma_client = PersistentClient(path=CHROMA_DIR)
collection = chroma_client.get_or_create_collection("books_rag")

# 6) Configuram Streamlit (fara emoji-uri).
st.set_page_config(page_title="Smart Book Recommender", layout="centered")
st.title("Smart Book Recommender")
st.write("Ask for a book recommendation by topic or interest.")

# 7) Initializam cheile din sesiune.
if "summary" not in st.session_state:
    st.session_state.summary = ""
if "first_title" not in st.session_state:
    st.session_state.first_title = ""
if "gpt_text" not in st.session_state:
    st.session_state.gpt_text = ""

# 8) UI principal: input de la utilizator + buton de recomandare.
user_input = st.text_input("Your question:")
submit = st.button("Get recommendation")

# 9) Logica principala la apasarea butonului.
if submit and user_input:
    if is_offensive_local(user_input) or is_offensive_gpt(user_input):
        st.warning("Please use respectful language.")
        st.stop()

    try:
        embedding_model = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
        emb_resp = client.embeddings.create(input=user_input, model=embedding_model)
        query_embedding = emb_resp.data[0].embedding

        results = collection.query(query_embeddings=[query_embedding], n_results=3)

        if not results["metadatas"] or not results["metadatas"][0]:
            st.warning("No recommendations found. Try a different topic.")
        else:
            top_titles = [meta.get("title", "Unknown title") for meta in results["metadatas"][0]]
            top_docs = results.get("documents", [[]])[0]

            st.subheader("Top 3 Recommendations:")
            for i, title in enumerate(top_titles):
                st.markdown(f"**{i + 1}. {title}**")

            st.session_state.first_title = top_titles[0]
            log_user_query(user_input, st.session_state.first_title)

            st.session_state.summary = get_summary_by_title(st.session_state.first_title)

            chat_model = os.getenv("CHAT_MODEL", "gpt-4o-mini")
            chat_response = client.chat.completions.create(
                model=chat_model,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that recommends books and explains them."},
                    {"role": "user", "content": user_input},
                    {"role": "assistant", "content": f"I recommend the book '{st.session_state.first_title}'."},
                    {"role": "user", "content": f"Can you show me the full summary for '{st.session_state.first_title}'?"},
                    {"role": "function", "name": "get_summary_by_title", "content": st.session_state.summary},
                ],
            )

            st.session_state.gpt_text = chat_response.choices[0].message.content or ""

            st.subheader(f"Summary for '{st.session_state.first_title}':")
            st.markdown(st.session_state.summary)
            st.subheader("GPT adds:")
            st.markdown(st.session_state.gpt_text)

    except Exception as e:
        st.error(f"Error: {e}")

# 10) TTS (Text-To-Speech) pentru raspunsul GPT (optional).
if st.session_state.gpt_text:
    if st.button("Listen to GPT response"):
        tts = gTTS(text=st.session_state.gpt_text)
        audio_data = BytesIO()
        tts.write_to_fp(audio_data)
        st.audio(audio_data.getvalue(), format="audio/mp3")
