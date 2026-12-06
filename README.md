# Wikipedia Chunked AI Agent

An autonomous ReAct AI agent built with **LangGraph** and **OpenAI (`gpt-4o-mini`)** that retrieves articles from Wikipedia, splits large texts into manageable 30-line chunks, and applies rate-limiting cooldowns (`time_stop`) to prevent IP blocks and context overflow.

## Features
- **Autonomous Multi-Page Search:** Uses LangGraph ReAct architecture to query multiple Wikipedia articles sequentially when needed.
- **Chunking & Rate Limiting:** Splits article text into 30-line chunks with a 10-second cooldown between batches.
- **Conversation Memory:** Powered by LangGraph `InMemorySaver` for multi-turn dialogue within a session.

## Tech Stack
- Python 3.10+
- LangGraph / LangChain
- OpenAI API (`gpt-4o-mini`)
- Wikipedia-API

## Setup & Run
1. Install dependencies:
   ```bash
   pip install wikipedia-api langchain-core langchain-openai langgraph python-dotenv
   ```
2. Create a `.env` file in the root directory and add your OpenAI API key:
   ```env
   OPENAI_API_KEY=your_api_key_here
   ```
3. Run the agent:
   ```bash
   python wiki_agent.py
   ```

## About the Author
Built at age 15 as my first step into autonomous AI agents and backend development. Currently studying C++, Python, and LLM agent architectures (LangGraph/LangChain).
