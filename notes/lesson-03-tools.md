# Lesson 3 — Create Tools for Your Agent

Source: user-provided video transcript and code summary.

## Main concept
Tools are Python functions that extend LLM capabilities with external data or operations. LangChain's `@tool` decorator registers a function and its metadata for an agent.

## Helper: generate_embedding
- Uses VoyageAI `voyage-3-lite` with `input_type="query"`.
- Returns the first embedding as a list of floats.
- It is a helper function, not an agent tool.

## Tool 1: get_information_for_question_answering
- Input: `user_query`.
- Queries `ai_agents.chunked_docs` with `$vectorSearch`.
- Index: `vector_index`; vector field: `embedding`.
- `numCandidates: 150`, `limit: 5`.
- `$project` includes `body` and the `vectorSearchScore` metadata (though returned context uses only `body`).
- Joins matching bodies with two newline characters.

## Tool 2: get_page_content_for_summarization
- Input: `user_query`, interpreted as the **exact document title**.
- Queries `ai_agents.full_docs` with `find_one`.
- Returns full `body` or `Document not found`.
- This tool retrieves text; the LLM will summarize it in a later lesson.

## Example direct tool tests
```python
answer = get_information_for_question_answering.invoke(
    "What are some best practices for data backups in MongoDB?"
)
summary = get_page_content_for_summarization.invoke(
    "Create a MongoDB Deployment"
)
```

These calls test retrieval, not the complete agent. The lesson removes them from `main()` before integrating the agent's decision-making process.

## Implementation note
Our workspace uses `langchain_core.tools.tool` and opens/closes database clients inside each tool, rather than reproducing the course's exact import and client lifetime. Function behavior and search parameters follow the supplied code summary.
