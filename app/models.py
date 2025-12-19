from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Literal


Status = Literal["applied", "interview", "offer", "rejected", "archived"]

@dataclass(frozen=True)
class Application:
    id: int
    company: str
    role: str
    location: Optional[str]
    link: Optional[str]
    status: Status
    date_applied: str
    follow_up_date: Optional[str]
    notes: Optional[str]