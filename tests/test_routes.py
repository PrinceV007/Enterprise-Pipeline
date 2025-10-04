from app import create_app

app = create_app()
client = app.test_client()

def test_health():
    res = client.get('/health')
    assert res.status_code == 200
    assert res.get_json()["status"] == "healthy"
