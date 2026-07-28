from typing import Any

from src.core.device import Device


class BrocadeSwitch(Device):
    def connect(self):
        pass

    def disconnect(self):
        pass

    def request(self, endpoint: str, method = "GET", payload: dict[str, Any] | None = None) -> dict[str, Any]:
        pass