"""Drafts a first reply to a support ticket with an OpenAI assistant."""
from openai import OpenAI

client = OpenAI()


def draft_reply(ticket: str) -> str:
    assistant = client.beta.assistants.create(
        name="Support reply drafter",
        instructions="Draft a short, friendly first reply to the customer's ticket.",
        model="gpt-6.2-sol",
    )
    thread = client.beta.threads.create()
    client.beta.threads.messages.create(thread_id=thread.id, role="user", content=ticket)
    run = client.beta.threads.runs.create_and_poll(thread_id=thread.id, assistant_id=assistant.id)
    messages = client.beta.threads.messages.list(thread_id=run.thread_id)
    return messages.data[0].content[0].text.value
