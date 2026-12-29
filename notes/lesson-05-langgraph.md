# Lesson 5 — Build the Agent's Decision-making Capabilities

Source: user-pasted transcript and code summary.

- LangGraph models multi-step workflows as **nodes** (processing), **edges** (connections), and **conditional edges** (decisions).
- `GraphState(TypedDict)` holds `messages: Annotated[list, add_messages]`; the reducer appends/merges messages rather than overwriting conversation history.
- **Agent node** invokes the LLM using messages and returns the AI response.
- **Tool node** executes the requested tool(s), returning `ToolMessage` entries tied to tool-call IDs.
- **Router** checks the latest AI message: tool calls → `tools`; otherwise → `END`.
- Workflow: `START → agent → tools → agent → ... → END`.
- `StateGraph(...).compile()` creates an executable application.
- The course streams node updates for debugging and demonstrates backup questions and named-page summarization.

Important implementation detail: the prompt chain from Lesson 4 expects `{"messages": [...]}`; our agent node passes that dictionary rather than a bare message list.
