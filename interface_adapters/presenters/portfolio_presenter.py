"""Presenter for the portfolio demo output."""

from domain.entities.retention_report import RetentionReport


class PortfolioPresenter:
    def render(self, report: RetentionReport) -> str:
        lines = [
            "Game Community Engagement Platform",
            "=" * 34,
            "",
            "Retention snapshot",
            f"- Total members: {report.total_members}",
            f"- Active members: {report.active_members}",
            f"- At-risk members: {report.at_risk_members}",
            f"- Verified members: {report.verified_members}",
            f"- Socially connected members: {report.socially_connected_members}",
            f"- Automated event coverage: {report.automation_coverage:.0%}",
            "",
            "Feature system",
        ]

        lines.extend(f"- {feature}" for feature in report.key_features)
        lines.append("")
        lines.append("Recommended retention plays")

        for recommendation in report.recommendations:
            lines.append(f"- {recommendation.title}: {recommendation.user_problem}")
            lines.append(f"  Response: {recommendation.system_response}")
            lines.append(f"  Metric: {recommendation.success_metric}")

        return "\n".join(lines)
