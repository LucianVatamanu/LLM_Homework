import os
import openai
import oracledb
from dotenv import load_dotenv
from chromadb import PersistentClient

# Load environment variables
load_dotenv()
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Oracle summary lookup tool (safe LOB conversion)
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

# GPT tool schema
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_summary_by_title",
            "description": "Get the full summary for an exact book title",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "Exact title of the book"
                    }
                },
                "required": ["title"]
            }
        }
    }
]

# GPT-based filter (optional - currently not active)
def is_offensive_gpt(user_input: str) -> bool:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a content filter. Respond only with 'yes' if the message contains offensive language. Respond with 'no' otherwise."},
            {"role": "user", "content": user_input}
        ]
    )
    return "yes" in response.choices[0].message.content.strip().lower()

# Connect to ChromaDB
chroma_client = PersistentClient(path="./chromadb_store")
collection = chroma_client.get_or_create_collection("books_rag")

print("\n Welcome to the Smart Book Recommender with Top 3 (CLI + Tool Calling)")
print("Ask for book suggestions or type 'exit'\n")

while True:
    user_input = input(" You: ")
    if user_input.strip().lower() == "exit":
        break

    try:
        # Step 1: embedding
        embedding = client.embeddings.create(
            input=user_input,
            model="text-embedding-3-small"
        ).data[0].embedding

        # Step 2: query top 3 from ChromaDB
        results = collection.query(query_embeddings=[embedding], n_results=3)

        if not results["metadatas"][0]:
            print(" No results found in ChromaDB.")
            continue

        top_titles = [meta["title"] for meta in results["metadatas"][0]]
        top_summaries = results["documents"][0]

        book_list_text = "\n".join([f"{i+1}. {title}" for i, title in enumerate(top_titles)])

        # Step 3: GPT response based on top 3 books
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that recommends books."},
                {"role": "user", "content": user_input},
                {"role": "assistant", "content": f"Here are the top 3 book suggestions for you:\n{book_list_text}"},
                {"role": "user", "content": f"Can you show me the full summary for '{top_titles[0]}'?"}
            ],
            tools=tools,
            tool_choice="auto"
        )

        message = response.choices[0].message

        if message.tool_calls:
            for tool_call in message.tool_calls:
                if tool_call.function.name == "get_summary_by_title":
                    import json
                    args = json.loads(tool_call.function.arguments)
                    summary = get_summary_by_title(args["title"])

                    followup = client.chat.completions.create(
                        model="gpt-4o-mini",
                        messages=[
                            {"role": "system", "content": "You are a helpful assistant."},
                            {"role": "user", "content": user_input},
                            {"role": "assistant", "content": f"Here are the top 3 book suggestions for you:\n{book_list_text}"},
                            {"role": "user", "content": f"Can you show me the full summary for '{top_titles[0]}'?"},
                            {"role": "function", "name": "get_summary_by_title", "content": summary}
                        ]
                    )
                    print(f" Top 3 recommendations:")
                    for i, t in enumerate(top_titles):
                        print(f"{i+1}. {t}")
                    print(f" Summary for '{top_titles[0]}':{summary}")
                    print(" GPT adds:", followup.choices[0].message.content)

        else:
            print(" GPT:", message.content)

    except Exception as e:
        print(" Error:", e)