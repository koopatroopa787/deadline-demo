"""Support ticket summariser: turns a raw customer ticket into a one-line summary."""
import os

MODEL = "gpt-6.2-sol"


def build_prompt(ticket: str) -> str:
    """Pure helper: wrap a ticket in summarisation instructions."""
    return f"Summarise this support ticket in one sentence:\n\n{ticket.strip()}"


def get_client():
    """Create the OpenAI client lazily so importing this module never needs a key."""
    if not os.environ.get("OPENAI_API_KEY"):
        return None
    from openai import OpenAI

    return OpenAI()


def summarise(ticket: str) -> str:
    client = get_client()
    if client is None:
        raise RuntimeError("Set OPENAI_API_KEY to summarise tickets.")
    response = client.responses.create(model=MODEL, input=build_prompt(ticket))
    return response.output_text


if __name__ == "__main__":
    print(summarise("My invoice was charged twice this month, please refund one."))
