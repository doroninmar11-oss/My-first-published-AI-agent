import time
import wikipediaapi
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

load_dotenv()
wiki_en = wikipediaapi.Wikipedia(user_agent='AnimeResearchAgent/1.0 (contact: dev@example.com)', language='en')
@tool
def wiki(page_title: str, max_chunks: int = 3) -> str:
    """Navigates to a Wikipedia page by its exact title (e.g., 'One Piece'), retrieves the text, splits it into chunks of 30 non-empty lines, and pauses for 10 seconds after each chunk."""
    print(f"[Wiki: {page_title}...]")
    time.sleep(2)
    page = wiki_en.page(page_title)
    if not page.exists():
        return 'Page not found bruh'
    lines = [line.strip() for line in page.text.split('\n') if line.strip()]
    ct = []
    chunk_size = 30
    for i in range(0, min(len(lines), chunk_size * max_chunks), chunk_size):
        chunk = lines[i:i + chunk_size]
        ct.extend(chunk)
        time.sleep(10)
    return '\n'.join(ct)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)
memory = InMemorySaver()
tools = [wiki]
agent = create_react_agent(model=llm, tools=tools, checkpointer=memory, prompt="You are a helpful assistant. Use the wiki tool to look up Wikipedia pages by exact title and summarize the answer for the user.")
config = {"configurable": {"thread_id": "wiki_test_1"}}
while True:
    u = input("\nU: ")
    if u.lower() in ["exit", "ex"]:
        break
    response = agent.invoke({"messages": [("user", u)]}, config=config)
    print(f"AI: {response['messages'][-1].content}")
