from typing import Protocol, Sequence

from domain.entities.community_member import CommunityMember
from domain.entities.engagement_event import EngagementEvent


class CommunityRepository(Protocol):
    def list_members(self) -> Sequence[CommunityMember]:
        ...

    def list_events(self) -> Sequence[EngagementEvent]:
        ...
