from dataclasses import dataclass, field
from typing import TypedDict, List

from pydantic import BaseModel, Field
from typing_extensions import Literal


@dataclass
class Stage:
    """
    A stage describes one step in immigration process.
    """

    title: str
    description: str
    takes_time: int


class Roadmap(BaseModel):
    stages: List[Stage] = field(default_factory=list)


class AgentState(TypedDict):
    """
    The shared state for the Immigration agent graph.
    """

    country: str
