from __future__ import annotations

import os
import sys

from openai import OpenAI


def require_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def main() -> int:
    try:
        client = OpenAI(
            api_key=require_env("DEEPSEEK_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL", "https://api.deepseek.com"),
        )
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_CHAT_MODEL", "deepseek-v4-flash"),
            messages=[{"role": "user", "content": "Reply with OK only."}],
            max_tokens=5,
        )
    except Exception as error:
        print(f"DeepSeek check failed: {error}", file=sys.stderr)
        return 1

    print(f"deepseek: ok ({response.choices[0].message.content!r})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
