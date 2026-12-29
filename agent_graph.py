"""Lessons 5–6: LangGraph agent with MongoDB-backed conversation checkpoints.

The tool-selection chain comes from agent_prompt.py. This module does not
perform API calls until build_graph/execute_graph are invoked.
"""
from typing import Annotated
from typing_extensions import TypedDict

from langchain_core.messages import ToolMessage
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.checkpoint.mongodb import MongoDBSaver

from agent_prompt import build_tool_selection_chain
from tools import tools


class GraphState(TypedDict):
    messages: Annotated[list, add_messages]


def agent(state: GraphState, llm_with_tools) -> dict:
    """Ask the tool-bound model for a response or tool calls."""
    response = llm_with_tools.invoke({"messages": state["messages"]})
    return {"messages": [response]}


def tool_node(state: GraphState, tools_by_name: dict) -> dict:
    """Execute tool calls and return matching ToolMessages."""
    outputs = []
    for call in state["messages"][-1].tool_calls:
        tool = tools_by_name[call["name"]]
        observation = tool.invoke(call["args"])
        outputs.append(
            ToolMessage(content=str(observation), tool_call_id=call["id"])
        )
    return {"messages": outputs}


def route_tools(state: GraphState):
    """Route pending tool calls to tools; otherwise finish."""
    messages = state.get("messages", [])
    if not messages:
        raise ValueError("Cannot route a graph without messages.")
    return "tools" if getattr(messages[-1], "tool_calls", None) else END


def init_graph(llm_with_tools, tools_by_name: dict, mongodb_client):
    """Compile the cyclical agent graph with MongoDB checkpoint memory."""
    graph = StateGraph(GraphState)
    graph.add_node("agent", lambda state: agent(state, llm_with_tools))
    graph.add_node("tools", lambda state: tool_node(state, tools_by_name))
    graph.add_edge(START, "agent")
    graph.add_edge("tools", "agent")
    graph.add_conditional_edges("agent", route_tools, {"tools": "tools", END: END})
    checkpointer = MongoDBSaver(mongodb_client)
    return graph.compile(checkpointer=checkpointer)


def build_graph(mongodb_client):
    """Prepare a tool-bound model and the graph using the existing client."""
    chain = build_tool_selection_chain()
    tools_by_name = {tool.name: tool for tool in tools}
    return init_graph(chain, tools_by_name, mongodb_client)


def execute_graph(app, thread_id: str, user_input: str) -> str:
    """Run one turn and return the final assistant message."""
    config = {"configurable": {"thread_id": thread_id}}
    result = app.invoke({"messages": [("user", user_input)]}, config=config)
    return str(result["messages"][-1].content)
