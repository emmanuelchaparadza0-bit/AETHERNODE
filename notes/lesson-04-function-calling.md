# Lesson 4 — Give the LLM Access to Tools

Sources: user-provided lesson transcript and official code summary:
https://github.com/mongodb-university/curriculum/blob/main/AI-Agents-with-MongoDB/01-Building-AI-Agents-with-MongoDB/lessons/04-give-the-llm-access-to-tools/L4.py

## 80/20 concepts
- **Function calling**: LLM produces a structured tool name and arguments; tool execution is a separate step.
- **ChatPromptTemplate**: defines instructions for the model.
- **MessagesPlaceholder(variable_name="messages")**: inserts a list of conversation messages into the prompt.
- **prompt.partial(tool_names=...)**: pre-fills a variable with comma-separated tool names.
- **llm.bind_tools(tools)**: provides tool schemas to the model.
- **prompt | bind_tools**: composes prompt formatting and model invocation.
- **.invoke({"messages": [...]})**: asks the chain for a response; **.tool_calls** exposes proposed calls.

## Tools
1. `get_information_for_question_answering` — broad questions; uses vector search over chunked docs.
2. `get_page_content_for_summarization` — named-page summaries; retrieves full page content.

## Prompt behavior
- Answer MongoDB documentation questions or summarize named technical documentation pages.
- Avoid rerunning tools unnecessarily.
- Say `I DON'T KNOW` when tool information is insufficient.

## Sample test queries
- "What are some best practices for data backups in MongoDB?" → question-answering tool.
- "Give me a summary of the page titled Create a MongoDB Deployment" → summarization tool.

## Corrections and caveats
The supplied code summary shows the system instructions as a single-element tuple in `ChatPromptTemplate.from_messages`; use `("system", "...")` instead. Because the template declares `messages`, invoke it using a dictionary containing a list of messages, not a bare list of strings. Our `agent_prompt.py` applies both fixes.

`temperature=0` increases consistency but does not guarantee deterministic output. The code does not yet execute tool calls or produce final grounded answers; that comes in the agent orchestration step. Running GPT-4o requests may incur API charges.
