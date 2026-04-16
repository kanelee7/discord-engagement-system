"""Application layer for retention strategy decisions.

The methods here are intentionally framed around user problems and system
responses rather than low-level command handling. That keeps the portfolio
focused on product reasoning.
"""

from domain.entities.campaign_recommendation import CampaignRecommendation
from domain.entities.retention_report import RetentionReport
from domain.repositories.community_repository import CommunityRepository
from config.settings import PortfolioSettings


class CommunityRetentionUseCases:
    def __init__(self, repository: CommunityRepository, settings: PortfolioSettings) -> None:
        self.repository = repository
        self.settings = settings

    def build_retention_report(self) -> RetentionReport:
        members = list(self.repository.list_members())
        events = list(self.repository.list_events())

        active_members = [
            member for member in members
            if member.last_active_days_ago < self.settings.inactivity_threshold_days
        ]
        at_risk_members = [
            member for member in members
            if member.last_active_days_ago >= self.settings.inactivity_threshold_days
        ]
        verified_members = [member for member in members if member.verified_wallet]
        socially_connected_members = [member for member in members if member.social_account_connected]
        automated_events = [event for event in events if event.automated]

        recommendations = self._build_recommendations(
            at_risk_count=len(at_risk_members),
            verified_count=len(verified_members),
            social_count=len(socially_connected_members),
        )

        return RetentionReport(
            total_members=len(members),
            active_members=len(active_members),
            at_risk_members=len(at_risk_members),
            verified_members=len(verified_members),
            socially_connected_members=len(socially_connected_members),
            automation_coverage=(len(automated_events) / len(events)) if events else 0.0,
            key_features=(
                "Role progression",
                "Wallet verification",
                "Social participation prompts",
                "Points and rewards",
                "Mini-games",
                "Event automation",
            ),
            recommendations=recommendations,
        )

    def _build_recommendations(
        self,
        at_risk_count: int,
        verified_count: int,
        social_count: int,
    ) -> tuple[CampaignRecommendation, ...]:
        recommendations: list[CampaignRecommendation] = []

        if at_risk_count >= self.settings.event_launch_threshold:
            recommendations.append(
                CampaignRecommendation(
                    title="Automated reactivation event",
                    target_segment="At-risk members",
                    user_problem="Members stop returning once the novelty of the server fades.",
                    system_response=(
                        "Trigger a scheduled event cycle that combines a low-friction mini-game, "
                        "time-boxed rewards, and role visibility to create a reason to come back."
                    ),
                    success_metric="7-day return rate among inactive members",
                    supporting_features=("Mini-games", "Event automation", "Points and rewards"),
                )
            )

        if verified_count < social_count:
            recommendations.append(
                CampaignRecommendation(
                    title="Identity-to-value onboarding",
                    target_segment="Socially active but unverified members",
                    user_problem="Users participate casually but do not cross the trust threshold needed for higher-value actions.",
                    system_response=(
                        "Use verification milestones to unlock premium roles, gated events, and "
                        "better reward multipliers without exposing private verification logic."
                    ),
                    success_metric="Verification completion rate",
                    supporting_features=("Wallet verification", "Role progression", "Points and rewards"),
                )
            )

        recommendations.append(
            CampaignRecommendation(
                title="Recognition loop for top contributors",
                target_segment="High-value members",
                user_problem="Top contributors churn when their effort is invisible or interchangeable.",
                system_response=(
                    "Convert contribution signals into visible status, social proof, and recurring "
                    "eligibility for community events."
                ),
                success_metric="Monthly retention of members above the high-value threshold",
                supporting_features=("Role progression", "Social participation prompts", "Event automation"),
            )
        )

        return tuple(recommendations)
