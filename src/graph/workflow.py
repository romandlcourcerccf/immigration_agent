import os
import sqlite3
from pathlib import Path

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph

from src.agents.immigration_agent import immigration_agent
from src.graph.state import AgentState


def build_graph(
    db_path: str = "data/checkpoints.db",
    interrupt_before=None,
):
    Path("data").mkdir(exist_ok=True)
    if db_path == "data/checkpoints.db":
        db_path = os.getenv("CHECKPOINT_DB", db_path)

    builder = StateGraph(AgentState)
    builder.add_node("immigration_agent", immigration_agent)
    builder.add_edge(START, "immigration_agent")
    builder.add_edge("immigration_agent", END)

    conn = sqlite3.connect(db_path, check_same_thread=False)
    checkpointer = SqliteSaver(conn)

    return builder.compile(
        checkpointer=checkpointer,
    )


graph = build_graph()
