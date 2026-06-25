from datetime import UTC, datetime

from langchain_core.tools import tool


@tool
def get_current_time() -> str:
    """Return the current UTC time. Use this when the user asks what time or date it is."""
    return datetime.now(UTC).isoformat()


TOOLS = [get_current_time]
