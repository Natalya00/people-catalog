from unittest.mock import Mock, patch

from app.services.external_api import ExternalApiClient, normalize_gender


def test_fetch_batch_single_object():
    mock_response = Mock()
    mock_response.raise_for_status = Mock()
    mock_response.json.return_value = {
        "LastName": "Сидоров",
        "FirstName": "Сидор",
        "Gender": "man",
    }

    with patch("requests.get", return_value=mock_response):
        api = ExternalApiClient(
            base_url="https://example.test/",
            rate_limit_seconds=0,
        )
        result = api.fetch_batch(1)
    
    assert len(result) == 1
    assert result[0]["LastName"] == "Сидоров"


def test_fetch_people_multiple_batches():
    batch = [{"LastName": f"User{i}", "FirstName": "Test", "Gender": "man"} for i in range(100)]

    mock_response = Mock()
    mock_response.raise_for_status = Mock()
    mock_response.json.return_value = batch

    with patch("requests.get", return_value=mock_response):
        api = ExternalApiClient(
            base_url="https://example.test/",
            max_per_request=100,
            rate_limit_seconds=0,
        )
        result = api.fetch_people(150)
    
    assert len(result) == 150


def test_normalize_gender():
    assert normalize_gender("woman") == "женский"
    assert normalize_gender("man") == "мужской"
    assert normalize_gender("FEMALE") == "женский"
    assert normalize_gender("MALE") == "мужской"

