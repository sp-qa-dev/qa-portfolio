import pytest
import requests

# Параметризация
@pytest.mark.parametrize("post_id, expected_status", [
    (1, 200),
    (50, 200),
    (9999, 404),
    (-1, 404)
])
def test_get_post_by_id(base_url, post_id, expected_status):
    response = requests.get(f"{base_url}/{post_id}")
    assert response.status_code == expected_status

# POST
def test_create_post(base_url):
    payload = {"title": "QA Automation", "body": "Python test", "userId": 1}
    response = requests.post(base_url, json=payload)
    assert response.status_code == 201
    assert response.json()["title"] == "QA Automation"

# PUT
def test_update_post(base_url):
    payload = {"id": 1, "title": "Updated", "body": "New text", "userId": 1}
    response = requests.put(f"{base_url}/1", json=payload)
    assert response.status_code == 200
    assert response.json()["title"] == "Updated"

# DELETE
def test_delete_post(base_url):
    response = requests.delete(f"{base_url}/1")
    assert response.status_code == 200
