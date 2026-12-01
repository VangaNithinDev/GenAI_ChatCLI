def trim_history(history, max_messages=10):
    """
    Keep the system prompt and the latest conversation messages.
    """

    system_message = history[0]

    conversation = history[1:]

    if len(conversation) > max_messages:
        conversation = conversation[-max_messages:]

    return [system_message] + conversation