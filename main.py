"""Public portfolio entry point for the community engagement platform.

The executable intentionally runs a deterministic demo instead of a live bot.
That keeps the repository safe to publish while still showing the system design.
"""

from config.settings import PortfolioSettings
from infrastructure.repositories.mock_community_repository import MockCommunityRepository
from interface_adapters.controllers.portfolio_demo_controller import PortfolioDemoController
from interface_adapters.presenters.portfolio_presenter import PortfolioPresenter
from use_cases.community_retention_use_cases import CommunityRetentionUseCases


def main() -> None:
    settings = PortfolioSettings()
    repository = MockCommunityRepository()
    use_cases = CommunityRetentionUseCases(repository=repository, settings=settings)
    presenter = PortfolioPresenter()
    controller = PortfolioDemoController(use_cases=use_cases, presenter=presenter)

    print(controller.render_portfolio_demo())


if __name__ == "__main__":
    main()
