"""Portfolio configuration.

The public version keeps configuration intentionally small and secret-free.
Anything that depended on private credentials in production is replaced by
mock data or abstract interfaces.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class PortfolioSettings:
    app_name: str = "Game Community Engagement Platform"
    inactivity_threshold_days: int = 7
    high_value_member_points: int = 500
    event_launch_threshold: int = 2
    currency_name: str = "community points"
