from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class User:
    id: int
    username: str
    email: str
    password_hash: str
    created_at: datetime = field(default_factory=datetime.now)
