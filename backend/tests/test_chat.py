from app.routes import chat


def test_send_message(client, monkeypatch):
    monkeypatch.setattr(chat, "run_agent", lambda session_id, message: f"echo: {message}")

    res = client.post("/api/chat", json={"session_id": "abc", "message": "hi"})

    assert res.status_code == 200
    assert res.json() == {"session_id": "abc", "response": "echo: hi"}


def test_get_history(client, monkeypatch):
    monkeypatch.setattr(
        chat,
        "get_history",
        lambda session_id: [{"role": "human", "content": "hi"}],
    )

    res = client.get("/api/chat/abc/history")

    assert res.status_code == 200
    assert res.json() == {
        "session_id": "abc",
        "messages": [{"role": "human", "content": "hi"}],
    }
