"""Pydantic models for strict semantic recipe validation."""

from typing import Any

from pydantic import BaseModel, ConfigDict


class Optimiser(BaseModel):
    """Optimiser configuration extracted from user instruction."""

    model_config = ConfigDict(extra="forbid")

    name: str
    args: dict[str, Any]


class SemanticRecipe(BaseModel):
    """Strict semantic recipe schema for backtesting instructions."""

    model_config = ConfigDict(extra="forbid")

    strategy_name: str
    rebalance_freq: str | None
    select: str | None
    RunAfterDate: str | None
    optimiser: Optimiser
