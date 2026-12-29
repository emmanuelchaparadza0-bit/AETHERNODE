"""MongoDB University AI agent tools (Lesson 3).

Requires MongoDB collections populated with the course documentation,
a matching Atlas vector search index, and VoyageAI credentials.
"""

import os

import voyageai
from langchain_core.tools import tool
from pymongo import MongoClient

import key_param

DB_NAME = "ai_agents"
VECTOR_INDEX_NAME = os.getenv("VECTOR_INDEX_NAME", "vector_index")


def generate_embedding(text: str) -> list[float]:
    """Embed a question using the same model as the indexed documentation."""
    client = voyageai.Client(api_key=os.getenv("VOYAGE_API_KEY"))
    response = client.embed([text], model="voyage-3-lite", input_type="query")
    return response.embeddings[0]


@tool
def get_information_for_question_answering(query: str) -> str:
    """Find relevant MongoDB documentation snippets for answering a question."""
    query_vector = generate_embedding(query)
    client = MongoClient(key_param.mongodb_uri)
    try:
        collection = client[DB_NAME]["chunked_docs"]
        pipeline = [
            {
                "$vectorSearch": {
                    "index": VECTOR_INDEX_NAME,
                    "path": "embedding",
                    "queryVector": query_vector,
                    "numCandidates": 100,
                    "limit": 5,
                }
            },
            {"$project": {"_id": 0, "body": 1}},
        ]
        documents = collection.aggregate(pipeline)
        context = "\n".join(doc.get("body", "") for doc in documents)
        return context or "No relevant documentation found."
    finally:
        client.close()


@tool
def get_page_content_for_summarization(title: str) -> str:
    """Retrieve the complete MongoDB documentation page with an exact title."""
    client = MongoClient(key_param.mongodb_uri)
    try:
        collection = client[DB_NAME]["full_docs"]
        document = collection.find_one({"title": title}, {"_id": 0, "body": 1})
        if not document:
            return f"No documentation page found with exact title: {title}"
        return document.get("body", "")
    finally:
        client.close()


tools = [get_information_for_question_answering, get_page_content_for_summarization]
