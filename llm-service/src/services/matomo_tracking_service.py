# Legal Reasoning Lab: modified 2026-12-29; offline derivative. See FORK-CHANGES.md.
"""Offline fork: retain the interface, never send telemetry or load credentials."""

class MatomoTrackingService:
    enabled = False

    def track_event(self, action, request_id="", category="llm_service", value=None):
        return None

matomo_service = MatomoTrackingService()
