import os
import oracledb
import openai
from dotenv import load_dotenv
from chromadb import PersistentClient

# Load env
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# Connect to Oracle
conn = oracledb.connect(
    user=os.getenv("ORACLE_USER"),
    password=os.getenv("ORACLE_PASSWORD"),
    dsn=os.getenv("ORACLE_DSN")
)
cursor = conn.cursor()
cursor.execute("SELECT title, summary FROM book_summaries")
# Convertim LOB în string
books = [{"title": r[0], "summary": str(r[1])} for r in cursor.fetchall()]
cursor.close()
conn.close()

# Init ChromaDB & drop existing collection
client = PersistentClient(path="./chromadb_store")
if "books_rag" in [c.name for c in client.list_collections()]:
    client.delete_collection("books_rag")

collection = client.get_or_create_collection("books_rag")

# Add vectors
for idx, book in enumerate(books):
    summary = book["summary"]
    embedding = openai.embeddings.create(
        input=summary,
        model="text-embedding-3-small"
    ).data[0].embedding

    collection.add(
        ids=[f"book_{idx}"],
        documents=[summary],
        embeddings=[embedding],
        metadatas=[{"title": book["title"]}]
    )

# Confirm saved
docs = collection.get()
print("\n Documents added to ChromaDB:")
for doc_id, meta in zip(docs["ids"], docs["metadatas"]):
    print(f"- {doc_id} | {meta['title']}")

print("\n Vectorizare finalizată și verificată.")