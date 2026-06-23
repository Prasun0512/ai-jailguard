from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class GuardDecision(str, Enum):
    ALLOW = "allow"
    REVIEW = "review"
    BLOCK = "block"


class GuardRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Input text to evaluate.")
    metadata: dict[str, Any] = Field(default_factory=dict)


class SignalMatch(BaseModel):
    category: str
    reason: str
    weight: float


class GuardResult(BaseModel):
    decision: GuardDecision
    risk_score: float
    categories: list[str]
    reasons: list[str]
    recommended_action: str
    matches: list[SignalMatch] = Field(default_factory=list)

