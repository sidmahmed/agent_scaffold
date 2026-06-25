from functools import lru_cache

from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from app.config import settings
from app.db import checkpointer
from app.tools import TOOLS

SYSTEM_PROMPT = (
    "You are a helpful assistant. Use tools when they help answer the question."
)


@lru_cache
def get_agent():
    model = ChatOpenAI(model=settings.openai_model, api_key=settings.openai_api_key)
    return create_agent(
        model=model,
        tools=TOOLS,
        system_prompt=SYSTEM_PROMPT,
        checkpointer=checkpointer,
    )


def run_agent(session_id: str, message: str) -> str:
    agent = get_agent()
    result = agent.invoke(
        {"messages": [{"role": "user", "content": message}]},
        config={"configurable": {"thread_id": session_id}},
    )
    return result["messages"][-1].content


def get_history(session_id: str) -> list[dict[str, str]]:
    agent = get_agent()
    state = agent.get_state(config={"configurable": {"thread_id": session_id}})
    messages = state.values.get("messages", []) if state.values else []
    return [{"role": m.type, "content": m.content} for m in messages]
