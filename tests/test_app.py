import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_health_returns_200(client):
    resp = client.get('/health')
    assert resp.status_code == 200

def test_health_returns_empty_body(client):
    resp = client.get('/health')
    assert resp.data == b''

def test_hello_returns_200(client):
    resp = client.get('/')
    assert resp.status_code == 200

def test_hello_returns_hello_world(client):
    resp = client.get('/')
    assert resp.data == b'Hello World'

def test_nonexistent_route_returns_404(client):
    resp = client.get('/nonexistent')
    assert resp.status_code == 404