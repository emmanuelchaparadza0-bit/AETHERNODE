# Lesson 3 — Building Tools for AI Agents

Source: user-provided MongoDB University video transcript.

## Core idea
Tools are specialized functions that extend an LLM with external data and actions. An agent chooses a tool, prepares arguments, calls it, and uses the response.

## Tool registration
LangChain's `@tool` decorator registers a Python function and exposes its name, description, and argument schema. Clear names and descriptions matter.

## Embedding helper
`generate_embedding(text)` uses VoyageAI's `voyage-3-lite` model with `input_type="query"`. It returns a list of floats; it is **not** decorated as a tool.

## Tool 1: get_information_for_question_answering
- Generate an embedding for the question.
- Run MongoDB `$vectorSearch` against `chunked_docs` using the configured vector index.
- Retrieve five relevant documents.
- `$project` their `body` fields.
- Join the bodies with newlines for the LLM's context.

## Tool 2: get_page_content_for_summarization
- Query `full_docs` with an exact `title` match.
- Project the full `body`.
- Return the body or an informative not-found message.

## Testing
The lesson directly invokes each tool: one asks about MongoDB backup best practices; the other retrieves `Create a MongoDB Deployment`. Test calls are then removed from `main()` before the next lesson.

## Important
This lesson describes tool implementations, not a complete decision-making agent. Production-grade testing is still needed.
