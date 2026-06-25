import sqlite3
from pathlib import Path

from langgraph.checkpoint.sqlite import SqliteSaver

DB_PATH = Path(__file__).resolve().parent.parent / "chat_history.db"

_connection = sqlite3.connect(DB_PATH, check_same_thread=False)
checkpointer = SqliteSaver(_connection)
