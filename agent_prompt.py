"""Lesson 4: give the LLM access to MongoDB documentation tools.

The model proposes structured tool calls; this chain does not execute them.
"""
from langchain_core.messages import HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI

import key_param
from tools import tools


def build_tool_selection_chain():
    """Create the official lesson's prompt + tool-bound LLM pipeline."""
    llm = ChatOpenAI(
        openai_api_key=key_param.openai_api_key,
        temperature=0,
        model="gpt-4o",
    )
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a helpful AI assistant."
                " You are provided with tools to answer questions and summarize technical documentation related to MongoDB."
                " Think step-by-step and use these tools to get the information required to answer the user query."
                " Do not re-run tools unless absolutely necessary."
                " If you are not able to get enough information using the tools, reply with I DON'T KNOW."
                " You have access to the following tools: {tool_names}.",
            ),
            MessagesPlaceholder(variable_name="messages"),
        ]
    )
    prompt = prompt.partial(tool_names=", ".join(tool.name for tool in tools))
    llm_with_tools = llm.bind_tools(tools)
    return prompt | llm_with_tools


def inspect_tool_choice(query: str):
    """Return proposed tool calls for a test question (without executing them)."""
    chain = build_tool_selection_chain()
    response = chain.invoke({"messages": [HumanMessage(content=query)]})
    return response.tool_calls
