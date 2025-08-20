from typing import TypedDict


class FileContent(TypedDict):
    timestamp: str
    status: int
    url: str
    request_method: str
    response_time: float
    http_user_agent: str


class AverageReport(TypedDict):
    handler: str
    total: int
    avg_response_time: float
