"""Dummy data for the public portfolio build."""

from domain.entities.community_member import CommunityMember
from domain.entities.engagement_event import EngagementEvent


DEMO_MEMBERS = (
    CommunityMember(
        member_id="member-001",
        display_name="AlphaRook",
        verified_wallet=True,
        social_account_connected=True,
        current_role="Raid Captain",
        points_balance=840,
        last_active_days_ago=1,
        event_participation_count=14,
    ),
    CommunityMember(
        member_id="member-002",
        display_name="NovaBloom",
        verified_wallet=False,
        social_account_connected=True,
        current_role="Quest Runner",
        points_balance=320,
        last_active_days_ago=8,
        event_participation_count=5,
    ),
    CommunityMember(
        member_id="member-003",
        display_name="PixelDrift",
        verified_wallet=True,
        social_account_connected=False,
        current_role="Guild Scout",
        points_balance=560,
        last_active_days_ago=3,
        event_participation_count=9,
    ),
    CommunityMember(
        member_id="member-004",
        display_name="EchoForge",
        verified_wallet=False,
        social_account_connected=False,
        current_role="New Recruit",
        points_balance=110,
        last_active_days_ago=12,
        event_participation_count=1,
    ),
    CommunityMember(
        member_id="member-005",
        display_name="RuneCircuit",
        verified_wallet=True,
        social_account_connected=True,
        current_role="Tournament Host",
        points_balance=1020,
        last_active_days_ago=2,
        event_participation_count=18,
    ),
)

DEMO_EVENTS = (
    EngagementEvent(
        event_id="event-101",
        category="weekly challenge",
        participant_count=37,
        automated=True,
        retention_goal="Bring lapsed players back with predictable scheduling.",
    ),
    EngagementEvent(
        event_id="event-102",
        category="social share quest",
        participant_count=22,
        automated=True,
        retention_goal="Turn external social activity into an in-community reward loop.",
    ),
    EngagementEvent(
        event_id="event-103",
        category="community tournament",
        participant_count=16,
        automated=False,
        retention_goal="Create high-intent moments for core members.",
    ),
)
