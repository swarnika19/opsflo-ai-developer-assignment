"""Strict schema for the structured output."""
from typing import Literal
from pydantic import BaseModel, Field


class Classification(BaseModel):
    category: Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
    priority: Literal["Low", "Medium", "High"]


class Complaint(Classification):
    complaint: str = Field(min_length=3, max_length=1000)
    method: Literal["llm", "rules"]
    created_at: str
