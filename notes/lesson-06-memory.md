# Lesson 6 — Add Memory to the Agent

Source: user-pasted transcript and code summary.

- **State** is the current workflow snapshot; **memory** retains context across steps or interactions.
- **Short-term memory**: conversation context within a session.
- **Long-term memory**: persistent information across sessions, such as preferences or prior summaries. This lesson implements short-term conversational memory, not a long-term personalization system.
- LangGraph's **checkpointer** saves graph state after steps.
- `MongoDBSaver(mongodb_client)` supplies a MongoDB-backed checkpointer.
- Compile with `graph.compile(checkpointer=checkpointer)`.
- Pass `config={"configurable": {"thread_id": thread_id}}` for each invocation.
- Reuse the same thread ID to recover prior messages in the conversation.
- The lesson describes collections `checkpoints` and `checkpoint_writes` in `checkpointing_db`.
- Test: ask about MongoDB backup best practices, then ask `What did I just ask you?` with the same thread ID.

Production considerations beyond the course: isolate thread IDs by authenticated user, set appropriate data retention and access controls, and avoid printing sensitive conversation history.
