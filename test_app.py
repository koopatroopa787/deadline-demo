from app import build_prompt


def test_build_prompt_wraps_ticket():
    prompt = build_prompt("  Login button is broken.  ")
    assert prompt.startswith("Summarise this support ticket")
    assert prompt.endswith("Login button is broken.")
