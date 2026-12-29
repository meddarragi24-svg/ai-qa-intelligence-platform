from dataclasses import dataclass


@dataclass
class Issue:
    issue_id: int
    title: str
    description: str
    priority: str
    status: str