"""Drafts a first reply to a support ticket with an OpenAI assistant."""
from openai import OpenAI

client = OpenAI()


def draft_reply(ticket: str) -> str:
    response = client.responses.create(
        model="gpt-6.2-sol",
        instructions="Draft a short, friendly first reply to the customer's ticket.",
        input=ticket,
    )
    return response.output_text
