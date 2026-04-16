from dataclasses import dataclass


@dataclass(frozen=True)
class CommunityMember:
    member_id: str
    display_name: str
    verified_wallet: bool
    social_account_connected: bool
    current_role: str
    points_balance: int
    last_active_days_ago: int
    event_participation_count: int
