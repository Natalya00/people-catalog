import time
from typing import Any

import requests

from app.config import settings

GENDER_LABELS = {
    "man": "мужской",
    "woman": "женский",
    "male": "мужской",
    "female": "женский",
}


def normalize_gender(value: str) -> str:
    key = (value or "").strip().lower()
    return GENDER_LABELS.get(key, value or "не указан")


def person_from_api_record(record: dict[str, Any]) -> dict[str, Any]:
    return {
        "gender": normalize_gender(str(record.get("Gender", ""))),
        "first_name": str(record.get("FirstName", "")).strip(),
        "last_name": str(record.get("LastName", "")).strip(),
        "phone": str(record.get("Phone", "")).strip(),
        "email": str(record.get("Email", "")).strip(),
        "address": str(record.get("Address", "")).strip(),
        "raw_data": record,
    }


class ExternalApiClient:
    def __init__(
        self,
        base_url: str | None = None,
        max_per_request: int | None = None,
        rate_limit_seconds: float | None = None,
    ):
        self.base_url = base_url or settings.external_api_url
        self.max_per_request = max_per_request or settings.api_max_per_request
        self.rate_limit_seconds = rate_limit_seconds or settings.api_rate_limit_seconds
        self._last_request_at = 0.0

    def _wait_rate_limit(self) -> None:
        elapsed = time.monotonic() - self._last_request_at
        if elapsed < self.rate_limit_seconds:
            time.sleep(self.rate_limit_seconds - elapsed)

    def fetch_batch(self, count: int) -> list[dict[str, Any]]:
        batch_size = min(count, self.max_per_request)
        self._wait_rate_limit()
        
        response = requests.get(
            self.base_url,
            params={
                "count": batch_size,
                "unescaped": "false",
            },
            timeout=60,
        )
        self._last_request_at = time.monotonic()
        response.raise_for_status()
        
        data = response.json()
        if isinstance(data, dict):
            return [data]
        return list(data)

    def fetch_people(self, count: int) -> list[dict[str, Any]]:
        if count <= 0:
            return []
        
        results: list[dict[str, Any]] = []
        remaining = count
        
        while remaining > 0:
            batch = self.fetch_batch(remaining)
            if not batch:
                break
            results.extend(batch)
            remaining = count - len(results)
        
        return results[:count]
