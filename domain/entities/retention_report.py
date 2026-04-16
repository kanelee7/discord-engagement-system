from dataclasses import dataclass
from typing import Tuple

from domain.entities.campaign_recommendation import CampaignRecommendation


@dataclass(frozen=True)
class RetentionReport:
    total_members: int
    active_members: int
    at_risk_members: int
    verified_members: int
    socially_connected_members: int
    automation_coverage: float
    key_features: Tuple[str, ...]
    recommendations: Tuple[CampaignRecommendation, ...]
