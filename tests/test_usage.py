from chatcli.usage import UsageTracker


class MockUsage:
    prompt_tokens = 100
    completion_tokens = 50
    total_tokens = 150


def test_usage_tracker():
    tracker = UsageTracker()

    tracker.add_usage(MockUsage())

    assert tracker.input_tokens == 100
    assert tracker.output_tokens == 50
    assert tracker.total_tokens == 150


def test_multiple_requests():
    tracker = UsageTracker()

    tracker.add_usage(MockUsage())
    tracker.add_usage(MockUsage())

    assert tracker.input_tokens == 200
    assert tracker.output_tokens == 100
    assert tracker.total_tokens == 300


def test_missing_usage():
    tracker = UsageTracker()

    tracker.add_usage(None)

    assert tracker.total_tokens == 0