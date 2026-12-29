# AETHERNODE

A hands-on workspace for learning AI agents, vector search, and intelligent systems.

## Current milestone: MongoDB AI Agents — Lesson 2

This starter adapts the MongoDB University environment-setup lesson. It initializes:
- MongoDB client and `ai_agents.chunked_docs` (for future vector retrieval).
- `ai_agents.full_docs` (for future full-document summarization).
- A GPT-4o model via LangChain.

**It does not yet implement a functioning AI agent.**

## Run locally

1. Install Python 3.10+.
2. Install packages: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill in your own credentials.
4. Run `python main.py`.

Never upload `.env` or publish your API keys. OpenAI API calls may incur charges.

## Source and learning

[MongoDB University lesson source](https://github.com/mongodb-university/curriculum/blob/main/AI-Agents-with-MongoDB/01-Building-AI-Agents-with-MongoDB/lessons/02-set-up-the-environment/L2.py)

The next milestones will add retrieval, agent decision logic, and memory as the course progresses.
