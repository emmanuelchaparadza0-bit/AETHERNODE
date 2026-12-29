"""Lesson 4: configure the LLM to select MongoDB documentation tools.

This module creates a prompt-to-model chain. Tool calls are generated,
but are not executed until a later agent workflow handles them.
"""

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

import key_param
from tools import tools


def build_tool_selection_chain():
    """Build a reusable chain with tool names in the prompt."""
    llm = ChatOpenAI(
        api_key=key_param.openai_api_key,
        temperature=0,
        model="gpt-4o",
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You help users with MongoDB documentation. "
                "Available tools: {tool_names}. "
                "Use the question-answering tool for general MongoDB questions "
                "and the page-content tool when asked to summarize a specific "
                "documentation page by its title. "
                "Choose the most appropriate tool and provide its required arguments.",
            ),
            ("human", "{input}"),
        ]
    )

    tool_names = ", ".join(tool.name for tool in tools)
    prompt = prompt.partial(tool_names=tool_names)
    llm_with_tools = llm.bind_tools(tools)
    return prompt | llm_with_tools


def inspect_tool_choice(query: str):
    """Test tool selection; this does not execute a MongoDB tool."""
    chain = build_tool_selection_chain()
    response = chain.invoke({"input": query})
    return response.tool_calls
