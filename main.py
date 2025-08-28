import os
import oracledb
import openai
from dotenv import load_dotenv
from chromadb import PersistentClient

# 1. Încarcă cheile de mediu din .env
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# 2. Conectare la OracleDB
conn = oracledb.connect(
    user=os.getenv("ORACLE_USER"),
    password=os.getenv("ORACLE_PASSWORD"),
    dsn=os.getenv("ORACLE_DSN")
)
cursor = conn.cursor()

# 3. Citire date din tabel
cursor.execute("SELECT title, summary FROM book_summaries")
books = [{"title": r[0], "summary": r[1]} for r in cursor.fetchall()]

cursor.close()
conn.close()

# 4. Inițializează ChromaDB local (cu salvare pe disc)
client = PersistentClient(path="./chromadb_store")
collection = client.get_or_create_collection("books_rag")

# 5. Vectorizare cu OpenAI embeddings + inserare în ChromaDB
# (comentează dacă ai rulat deja vectorizarea)
for idx, book in enumerate(books):
    content = book['summary']
    embedding = openai.embeddings.create(
        input=content,
        model="text-embedding-3-small"
    ).data[0].embedding

    collection.add(
        ids=[f"book_{idx}"],
        documents=[content],
        embeddings=[embedding],
        metadatas=[{"title": book['title']}]
    )

# client.persist()
print(" Books vectorized and stored in ChromaDB!")

# 6. Test: interogare semantică în colecție
query = "totalitarianism and surveillance"
results = collection.query(query_texts=[query], n_results=1)

if results["metadatas"][0]:  # doar dacă a fost găsit ceva
    recommended_title = results["metadatas"][0][0]["title"]
    recommended_summary = results["documents"][0][0]

    print("\n Top recommendation:", recommended_title)

    # 7. Interogare conversațională cu GPT-4o-mini
    chat_response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful book recommendation assistant."},
            {"role": "user", "content": f"Can you recommend a book about rebellion and surveillance?"},
            {"role": "assistant", "content": f"I suggest '{recommended_title}'."},
            {"role": "user", "content": f"Can you tell me more about it? Here’s the summary:\n\n{recommended_summary}"}
        ]
    )

    print("\n GPT-4o-mini response:")
    print(chat_response.choices[0].message["content"])

else:
    print(" No results found in ChromaDB for your query.")
