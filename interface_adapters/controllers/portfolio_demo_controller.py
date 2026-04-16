"""Thin orchestration layer for the public demo.

This stands in for the Discord controller layer from the production project.
The controller remains small on purpose: system decisions live in use cases,
while presentation formatting lives in the presenter.
"""

from interface_adapters.presenters.portfolio_presenter import PortfolioPresenter
from use_cases.community_retention_use_cases import CommunityRetentionUseCases


class PortfolioDemoController:
    def __init__(
        self,
        use_cases: CommunityRetentionUseCases,
        presenter: PortfolioPresenter,
    ) -> None:
        self.use_cases = use_cases
        self.presenter = presenter

    def render_portfolio_demo(self) -> str:
        report = self.use_cases.build_retention_report()
        return self.presenter.render(report)
