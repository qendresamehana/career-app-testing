from app import app
from unittest.mock import patch

# UNIT TEST
def test_add_job():
    client = app.test_client()

    response = client.post('/jobs', json={
        "title": "Developer",
        "company": "Google"
    })

    assert response.status_code == 201
    assert response.json["title"] == "Developer"


# INTEGRATION TEST
def test_full_flow():
    client = app.test_client()

    job = client.post('/jobs', json={
        "title": "Tester",
        "company": "Amazon"
    }).json

    response = client.post('/apply', json={
        "job_id": job["id"],
        "name": "Nim"
    })

    assert response.status_code == 201


# API TEST
def test_get_jobs():
    client = app.test_client()

    response = client.get('/jobs')

    assert response.status_code == 200
    assert isinstance(response.json, list)


# MOCK TEST
def fake_jobs():
    return [{"id": 1, "title": "Mock Job", "company": "Test"}]

@patch('app.jobs', fake_jobs())
def test_mock_jobs():
    client = app.test_client()

    response = client.get('/jobs')

    assert response.json[0]["title"] == "Mock Job"