from datetime import datetime, timezone

from langchain_core.tools import tool


@tool
def get_current_time() -> str:
    """Return the current UTC time. Use this when the user asks what time or date it is."""
    return datetime.now(timezone.utc).isoformat()


TOOLS = [get_current_time]
