from dataclasses import dataclass


@dataclass(frozen=True)
class EngagementEvent:
    event_id: str
    category: str
    participant_count: int
    automated: bool
    retention_goal: str
