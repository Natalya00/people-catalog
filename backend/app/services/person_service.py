import math

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Person
from app.services.external_api import ExternalApiClient, person_from_api_record


class PersonService:
    def __init__(self, db: Session, api_client: ExternalApiClient | None = None):
        self.db = db
        self.api_client = api_client or ExternalApiClient()

    def count(self) -> int:
        return self.db.scalar(select(func.count()).select_from(Person)) or 0

    def get_by_id(self, person_id: int) -> Person | None:
        return self.db.get(Person, person_id)

    def get_random(self) -> Person | None:
        return self.db.scalar(select(Person).order_by(func.random()).limit(1))

    def list_paginated(self, page: int, page_size: int) -> tuple[list[Person], int]:
        page = max(page, 1)
        page_size = min(max(page_size, 1), 100)
        total = self.count()
        offset = (page - 1) * page_size
        items = list(
            self.db.scalars(
                select(Person).order_by(Person.id).offset(offset).limit(page_size)
            )
        )
        return items, total

    def save_records(self, records: list[dict]) -> int:
        if not records:
            return 0
        people = [Person(**person_from_api_record(record)) for record in records]
        self.db.add_all(people)
        self.db.commit()
        return len(people)

    def load_from_api(self, count: int) -> int:
        records = self.api_client.fetch_people(count)
        return self.save_records(records)
