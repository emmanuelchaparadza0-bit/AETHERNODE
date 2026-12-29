"""Lesson 3: tools for the MongoDB documentation AI agent.

Requires populated MongoDB collections and a matching Atlas vector index.
"""

from typing import List

import voyageai
from langchain_core.tools import tool
from pymongo import MongoClient

import key_param


def generate_embedding(text: str) -> List[float]:
    """Generate a VoyageAI query embedding."""
    embedding_model = voyageai.Client(api_key=key_param.voyage_api_key)
    return embedding_model.embed(
        [text], model="voyage-3-lite", input_type="query"
    ).embeddings[0]


@tool
def get_information_for_question_answering(user_query: str) -> str:
    """Retrieve relevant MongoDB documentation chunks using vector search."""
    query_embedding = generate_embedding(user_query)
    client = MongoClient(key_param.mongodb_uri)
    try:
        vs_collection = client["ai_agents"]["chunked_docs"]
        pipeline = [
            {
                "$vectorSearch": {
                    "index": "vector_index",
                    "path": "embedding",
                    "queryVector": query_embedding,
                    "numCandidates": 150,
                    "limit": 5,
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "body": 1,
                    "score": {"$meta": "vectorSearchScore"},
                }
            },
        ]
        results = vs_collection.aggregate(pipeline)
        return "\n\n".join(doc.get("body", "") for doc in results)
    finally:
        client.close()


@tool
def get_page_content_for_summarization(user_query: str) -> str:
    """Retrieve a complete documentation page by its exact title."""
    client = MongoClient(key_param.mongodb_uri)
    try:
        full_collection = client["ai_agents"]["full_docs"]
        document = full_collection.find_one(
            {"title": user_query}, {"_id": 0, "body": 1}
        )
        return document["body"] if document else "Document not found"
    finally:
        client.close()


tools = [
    get_information_for_question_answering,
    get_page_content_for_summarization,
]
