class UsageTracker:

    def __init__(self):
        self.input_tokens = 0
        self.output_tokens = 0
        self.total_tokens = 0

    def add_usage(self, usage):
        """Add token usage returned by the API."""

        if usage is None:
            return

        self.input_tokens += usage.prompt_tokens or 0
        self.output_tokens += usage.completion_tokens or 0
        self.total_tokens += usage.total_tokens or 0

    def display(self):
        """Display accumulated token usage."""

        print("\n========== TOKEN USAGE ==========")
        print(f"Input tokens:  {self.input_tokens}")
        print(f"Output tokens: {self.output_tokens}")
        print(f"Total tokens:  {self.total_tokens}")
        print("=================================\n")