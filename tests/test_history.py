from chatcli.history import trim_history


def test_trim_history():
    history = [
        {"role": "system", "content": "You are helpful."}
    ]

    for i in range(1, 8):
        history.append({
            "role": "user",
            "content": f"Question {i}"
        })

        history.append({
            "role": "assistant",
            "content": f"Answer {i}"
        })

    result = trim_history(history, max_messages=4)

    assert len(result) == 5
    assert result[0]["role"] == "system"
    assert result[1]["content"] == "Question 6"
    assert result[-1]["content"] == "Answer 7"