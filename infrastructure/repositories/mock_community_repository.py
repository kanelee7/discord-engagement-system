"""Mock repository used by the public portfolio version.

The original production bot pulled from live Discord state and external
services. This version uses seeded examples so readers can inspect the logic
without exposing private data flows.
"""

from infrastructure.sample_data.demo_seed import DEMO_EVENTS, DEMO_MEMBERS


class MockCommunityRepository:
    def list_members(self):
        return DEMO_MEMBERS

    def list_events(self):
        return DEMO_EVENTS
