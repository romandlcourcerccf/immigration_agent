import json
import os

from langchain_core.messages import HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

from src.graph.state import Roadmap, AgentState


MODEL_NAME = os.getenv("OLLAMA_MODEL", "gemma4:e4b")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

PLANNER_SYSTEM_PROMPT = """You are an immigration consultant. Your job is to
help someone in immigration process. Read files a give you and  create a structured roadmap of immigration for given country.
Give detailed explonatiion of the pricess from the begining to obtaining permanent residence. 

Rules:
- Aim not more 20 stages
"""


def build_planner_llm() -> ChatOllama:
    return ChatOllama(model=MODEL_NAME, base_url=OLLAMA_BASE_URL, temperature=0.1)


def immigration_agent(state: AgentState):
    """
    LangGraph node: Curriculum Planner

    Reads:  state["country"]
    Writes: state["roadmap"], state["messages"], state["error"]
    """

    country = state["country"]

    llm = build_planner_llm()

    messages = [
        SystemMessage(content=PLANNER_SYSTEM_PROMPT),
        HumanMessage(content=f"Create immegration plan for : {country}"),
    ]

    response = llm.with_structured_output(Roadmap).invoke(messages)

    print(response.stages[0])
