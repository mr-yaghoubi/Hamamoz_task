from dataclasses import dataclass
from datetime import datetime


@dataclass
class LogEntry:
    ip: str
    ident: str
    user: str
    timestamp: datetime
    method: str
    url: str
    http_version: str
    status: int
    bytes_sent: int | None
    referrer: str
    user_agent: str

    def is_error(self):
        return self.status >= 400
