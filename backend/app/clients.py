from __future__ import annotations

import json
from typing import Iterable, List, Optional, Sequence

from openai import APIError, AzureOpenAI, OpenAI
import httpx

from .config import Settings


class OpenAIClient:
    """Thin wrapper around OpenAI-compatible chat and optional embedding APIs."""

    def __init__(self, settings: Settings):
        chat = settings.chat
        embed = settings.embedding

        chat.ensure_valid("chat model", require_api_version=chat.provider == "azure")
        if embed:
            embed.ensure_valid(
                "embedding model",
                require_api_version=embed.provider == "azure",
            )

        self.chat_model = chat.model
        self.embedding_model = embed.model if embed else ""

        # 配置超时时间
        timeout = httpx.Timeout(30.0, connect=10.0)

        self._chat_client = self._create_client(chat, timeout)
        self._embed_client = self._create_client(embed, timeout) if embed else None

    def _create_client(self, config, timeout: httpx.Timeout):
        if config.provider == "azure":
            return AzureOpenAI(
                api_key=config.api_key,
                api_version=config.api_version,
                azure_endpoint=config.base_url,
                timeout=timeout,
                max_retries=3,
            )
        return OpenAI(
            api_key=config.api_key,
            base_url=config.base_url,
            timeout=timeout,
            max_retries=3,
        )

    def create_chat_completion(
        self,
        messages: Sequence[dict],
        temperature: float = 0.2,
        max_tokens: Optional[int] = None,
    ) -> str:
        try:
            response = self._chat_client.chat.completions.create(
                model=self.chat_model,
                messages=list(messages),
                temperature=temperature,
                max_tokens=max_tokens,
            )
        except APIError as error:
            print(f"OpenAI chat completion failed: {error}")
            raise RuntimeError(f"OpenAI chat completion failed: {error}") from error
        except Exception as error:
            print(f"Unexpected error in chat completion: {error}")
            raise RuntimeError(f"Unexpected error in chat completion: {error}") from error

        return response.choices[0].message.content or ""

    def create_embedding(self, texts: Iterable[str]) -> List[List[float]]:
        payload = list(texts)
        if not payload:
            return []
        if self._embed_client is None or not self.embedding_model:
            raise RuntimeError("Embedding model is not configured.")

        try:
            response = self._embed_client.embeddings.create(
                model=self.embedding_model,
                input=payload,
            )
            print(f"Successfully created embeddings for {len(payload)} texts")
        except APIError as error:
            print(f"OpenAI embedding request failed: {error}")
            raise RuntimeError(f"OpenAI embedding request failed: {error}") from error
        except Exception as error:
            print(f"Unexpected error in embedding request: {error}")
            raise RuntimeError(f"Unexpected error in embedding request: {error}") from error

        # Order is preserved, so align embeddings with the original payload.
        return [item.embedding for item in response.data]

    def structured_completion(
        self,
        system_prompt: str,
        user_prompt: str,
        *,
        temperature: float = 0.0,
    ) -> str:
        """Helper that wraps the JSON-style completion pattern."""
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]
        return self.create_chat_completion(messages, temperature=temperature)

    @staticmethod
    def to_json(text: str) -> dict:
        try:
            return json.loads(text)
        except json.JSONDecodeError as error:
            raise ValueError("The model returned an invalid JSON payload.") from error
