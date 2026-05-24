from unittest.mock import Mock, patch

from app.services.person_service import PersonService


MOCK_API_DATA = [
    {
        "LastName": "Петрова",
        "FirstName": "Анна",
        "Gender": "woman",
        "Phone": "+7 (911) 111-11-11",
        "Email": "anna@test.ru",
        "Address": "Россия, г. Казань",
    }
]


def test_list_empty(client):
    response = client.get("/api/people?page=1&page_size=10")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 0
    assert data["items"] == []


def test_load_people_mocked(client):
    with patch(
        "app.services.person_service.PersonService.load_from_api",
        new=Mock(return_value=2),
    ) as mock_load:
        response = client.post("/api/people/load", json={"count": 2})
    assert response.status_code == 200
    assert response.json()["loaded"] == 2
    mock_load.assert_called_once_with(2)


def test_get_person_and_random(client, db_session):
    service = PersonService(db_session)
    service.save_records(MOCK_API_DATA)
    person_id = service.list_paginated(1, 1)[0][0].id

    detail = client.get(f"/api/people/{person_id}")
    assert detail.status_code == 200
    assert detail.json()["first_name"] == "Анна"

    random_resp = client.get("/api/people/random")
    assert random_resp.status_code == 200

    missing = client.get("/api/people/99999")
    assert missing.status_code == 404


def test_load_validation(client):
    bad = client.post("/api/people/load", json={"count": 0})
    assert bad.status_code == 400
