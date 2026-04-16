from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class CampaignRecommendation:
    title: str
    target_segment: str
    user_problem: str
    system_response: str
    success_metric: str
    supporting_features: Tuple[str, ...]
