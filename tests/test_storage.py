from chatcli.storage import save_conversation


def test_save_conversation(tmp_path, monkeypatch):

    monkeypatch.chdir(tmp_path)

    history = [
        {"role": "system", "content": "You are helpful."},
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi there!"}
    ]

    file_path = save_conversation(history)

    assert file_path.exists()

    content = file_path.read_text(encoding="utf-8")

    assert "Hello" in content
    assert "Hi there!" in content
    assert "SYSTEM" in content