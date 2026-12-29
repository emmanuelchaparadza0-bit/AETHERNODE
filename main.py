"""AETHERNODE: MongoDB AI agent environment starter (Lesson 2)."""

import key_param
from pymongo import MongoClient
from langchain_openai import ChatOpenAI


def init_mongodb():
    """Return MongoDB client and the two course collections."""
    mongodb_client = MongoClient(key_param.mongodb_uri)
    db = mongodb_client["ai_agents"]
    vs_collection = db["chunked_docs"]
    full_collection = db["full_docs"]
    return mongodb_client, vs_collection, full_collection


def main():
    """Initialize database references and the LLM (not yet a full agent)."""
    mongodb_client, vs_collection, full_collection = init_mongodb()
    llm = ChatOpenAI(
        api_key=key_param.openai_api_key,
        temperature=0,
        model="gpt-4o",
    )
    print("AETHERNODE starter initialized.")
    mongodb_client.close()


if __name__ == "__main__":
    main()
