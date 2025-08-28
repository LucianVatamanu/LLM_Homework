import os
import openai
from chromadb import PersistentClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Connect to ChromaDB
chroma_client = PersistentClient(path="./chromadb_store")
collection = chroma_client.get_or_create_collection("books_rag")

# Show all vector IDs and titles
print("\n Document IDs in collection:")
try:
    all_docs = collection.get()
    for doc_id, meta in zip(all_docs["ids"], all_docs["metadatas"]):
        print(f"- ID: {doc_id} | Title: {meta['title']}")
except Exception as e:
    print(" Error while listing documents:", e)

print("\n Welcome to the Smart Book Recommender (CLI)")
print("Type your question (or type 'exit' to quit)\n")

while True:
    user_input = input(" You: ")
    if user_input.strip().lower() == "exit":
        break

    try:
        # Generate embedding for the query
        query_embedding = client.embeddings.create(
            input=user_input,
            model="text-embedding-3-small"
        ).data[0].embedding

        results = collection.query(query_embeddings=[query_embedding], n_results=1)

        if results["metadatas"][0]:
            recommended_title = results["metadatas"][0][0]["title"]
            recommended_summary = results["documents"][0][0]

            # Chat completion with GPT-4o-mini
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that recommends books."},
                    {"role": "user", "content": user_input},
                    {"role": "assistant", "content": f"I suggest '{recommended_title}'."},
                    {"role": "user", "content": f"Can you tell me more about it?\n\nSummary:\n{recommended_summary}"}
                ]
            )

            print(f"\n Recommended: {recommended_title}")
            print(" GPT says:", response.choices[0].message.content)
            print("-" * 60)

        else:
            print(" No book found for that query. Try different words.")

    except Exception as e:
        print(" Error while querying or embedding:", e)