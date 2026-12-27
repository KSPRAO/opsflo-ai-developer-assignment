from datetime import datetime, timezone
from typing import Literal
from pydantic import BaseModel, Field

CategoryType = Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
PriorityType = Literal["Low", "Medium", "High"]


class ComplaintAnalysis(BaseModel):
    complaint: str = Field(..., min_length=1, description="Original natural-language complaint")
    category: CategoryType = Field(..., description="One of Electrical, Mechanical, Sensor, Unknown")
    priority: PriorityType = Field(..., description="One of Low, Medium, High")
    reason: str = Field(..., min_length=1, description="Short justification for classification and priority")
    created_at: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(),
        description="UTC ISO-8601 timestamp",
    )