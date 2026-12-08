
from app import app, r
from unittest.mock import patch


def test_home_returns_success():
    with patch.object(r, "incr", return_value=1):
        response = app.test_client().get("/")

    assert response.status_code == 200
    assert b"Hello from Docker! Visits: 1" in response.data


def test_home_increments_redis_counter():
    with patch.object(r, "incr", return_value=5) as mock_incr:
        app.test_client().get("/")

    mock_incr.assert_called_once_with("visits")
