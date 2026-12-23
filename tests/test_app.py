from app.app import app


def test_create_and_list():
    c = app.test_client()
    assert c.post("/api/tasks", json={"title": "demo"}).status_code == 201
    assert any(t["title"] == "demo" for t in c.get("/api/tasks?q=demo").get_json())


def test_rejects_empty_title():
    assert app.test_client().post("/api/tasks", json={}).status_code == 400
