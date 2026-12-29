# Lesson 4 — Function Calling and Tool Binding

Source: user-provided MongoDB University video transcript.

## Main idea
Function calling lets an LLM produce structured tool requests: a tool/function name and formatted arguments. The model chooses a tool based on the user's question. Tool-call formats and capabilities can vary by model provider.

## LangChain workflow
1. Initialize GPT-4o with `temperature=0`.
2. Define a prompt that describes how and when to use tools.
3. Include a `{tool_names}` placeholder.
4. Extract tool names, join them with commas, and fill the placeholder using `prompt.partial(tool_names=...)`.
5. Bind the two MongoDB tools with `llm.bind_tools(tools)`.
6. Compose `prompt | llm_with_tools`.
7. Call `chain.invoke(...)` and inspect the response's `tool_calls` field.

## Test prompts
- `What are some best practices for data backups in MongoDB?` should select `get_information_for_question_answering`.
- `Give me a summary of the page titled Create a MongoDB Deployment` should select `get_page_content_for_summarization`.

## Critical distinction
The lesson demonstrates **tool selection and argument formatting**, not the full execution of a tool call or final response generation. Test calls are removed after demonstration.

## Practical caveat
`temperature=0` tends to improve consistency but does not guarantee perfectly deterministic output. Model access and API usage may incur costs.

## Workspace
`agent_prompt.py` implements a prompt/tool-selection chain based on the transcript; the exact official prompt text was not included in the supplied transcript.
