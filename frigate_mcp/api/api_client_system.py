from typing import Any

from .api_client_base import ApiClientBase


class ApiClientSystem(ApiClientBase):
    """System status and monitoring API operations."""

    def get_system_status(self) -> dict[str, Any]:
        """Retrieve the status of the target system."""
        return self.request("GET", "/health")
