from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Category = Literal["wifi", "lab_equipment", "hostel", "transport", "other"]
Status = Literal["received", "pending_approval", "assigned", "rejected"]


class ComplaintInput(BaseModel):
    student_id: str = Field(min_length=1)
    text: str = Field(min_length=5, max_length=2000)
    location: str = Field(min_length=1)


class WorkOrder(BaseModel):
    title: str
    steps: list[str]
    estimated_cost: float = Field(ge=0)


class ComplaintState(ComplaintInput):
    model_config = ConfigDict(extra="forbid")

    ticket_id: str
    category: Category = "other"
    duplicate_of: str | None = None
    is_hotspot: bool = False
    urgency: int = Field(default=1, ge=1, le=5)
    confidence: float = Field(default=0, ge=0, le=1)
    department: str | None = None
    work_order: WorkOrder | None = None
    status: Status = "received"
    supervisor_note: str | None = None
