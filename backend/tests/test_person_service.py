from app.models import Person
from app.services.external_api import person_from_api_record
from app.services.person_service import PersonService


SAMPLE_RECORD = {
    "LastName": "Иванов",
    "FirstName": "Иван",
    "Gender": "man",
    "Phone": "+7 (900) 000-00-00",
    "Email": "ivan@test.ru",
    "Address": "Россия, г. Москва",
}


def test_person_from_api_record_normalizes_gender():
    mapped = person_from_api_record(SAMPLE_RECORD)
    assert mapped["gender"] == "мужской"
    assert mapped["first_name"] == "Иван"
    assert mapped["last_name"] == "Иванов"


def test_save_and_paginate(db_session):
    service = PersonService(db_session)
    service.save_records([SAMPLE_RECORD, {**SAMPLE_RECORD, "FirstName": "Пётр"}])
    assert service.count() == 2
    items, total = service.list_paginated(page=1, page_size=1)
    assert total == 2
    assert len(items) == 1


def test_get_by_id_and_random(db_session):
    service = PersonService(db_session)
    service.save_records([SAMPLE_RECORD])
    from sqlalchemy import select

    person = db_session.scalar(select(Person).limit(1))
    assert service.get_by_id(person.id) is not None
    assert service.get_random() is not None
