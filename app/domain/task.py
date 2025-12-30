from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional

class TaskStatus(str, Enum):
    pending = "pending"
    in_progress = "in_progress"
    done = "done"

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str]
    status: TaskStatus = TaskStatus.pending
    created_at: datetime = field(default_factory=datetime.now)