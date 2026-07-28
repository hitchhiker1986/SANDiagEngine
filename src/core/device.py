from abc import ABC, abstractmethod
from typing import Any, Literal


class Device(ABC):

    def __init__(
        self,
        host: str,
        username: str,
        password: str,
        api_root: str,
        headers: dict[str, str] | None = None,
        verify_ssl: bool = False,
        timeout: int = 10,
    ):
        self.host = host
        self.username = username
        self.password = password
        self.api_root = api_root
        self.headers = headers or {}
        self.verify_ssl = verify_ssl
        self.timeout = timeout

        self._session = None

    def build_url(self, endpoint: str) -> str:
        return f"{self.api_root.rstrip('/')}/{endpoint.lstrip('/')}"

    @abstractmethod
    def connect(self) -> None:
        ...


    @abstractmethod
    def disconnect(self) -> None:
        ...


    @abstractmethod
    def request(self, endpoint: str, method: Literal["GET", "POST", "PUT", "PATCH", "DELETE"] = "GET", payload: dict[str, Any] | None = None) -> dict[str, Any]:
        ...