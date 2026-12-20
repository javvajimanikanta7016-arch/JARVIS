import time

from ollama import chat
import pytest


@pytest.mark.integration
def test_qwen_fast_mode():

    prompt = "hi"

    start = time.perf_counter()

    response = chat(
        model="qwen3:4b",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        think=False,
        keep_alive="15m",
    )

    elapsed = time.perf_counter() - start

    content = (
        response.message.content or ""
    ).strip()

    thinking = getattr(
        response.message,
        "thinking",
        None,
    )


    print()
    print(
        "========== PYTHON OLLAMA TEST =========="
    )

    print(
        f"Time: {elapsed:.3f}s"
    )

    print()
    print("CONTENT:")
    print(
        repr(content)
    )

    print()
    print("THINKING:")
    print(
        repr(thinking)
    )

    print(
        "========================================="
    )

    assert content, "Ollama returned an empty response"


if __name__ == "__main__":
    test_qwen_fast_mode()