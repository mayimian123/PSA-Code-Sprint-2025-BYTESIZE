from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv


# Automatically load environment variables from a .env file if present.
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_DATA_DIR = BASE_DIR / "data"
DEFAULT_RAG_SOURCE = DEFAULT_DATA_DIR / "content_psa.txt"
DEFAULT_PROMPT_DIR = BASE_DIR / "prompt"


@dataclass
class ModelConfig:
    """Configuration for an OpenAI-compatible model endpoint."""

    provider: str
    api_key: str
    model: str
    base_url: str = ""
    api_version: str = ""

    def ensure_valid(self, label: str, *, require_api_version: bool = False) -> None:
        missing = []
        if not self.api_key:
            missing.append("api_key")
        if not self.model:
            missing.append("model")
        if not self.base_url:
            missing.append("base_url")
        if require_api_version and not self.api_version:
            missing.append("api_version")

        if missing:
            fields = ", ".join(missing)
            raise RuntimeError(f"Missing {label} configuration: {fields}")

    @property
    def is_configured(self) -> bool:
        return bool(self.api_key and self.model and self.base_url)


def create_chat_config() -> ModelConfig:
    provider = os.getenv("CHAT_PROVIDER", "deepseek").strip().lower()
    if provider == "azure":
        return ModelConfig(
            provider=provider,
            api_key=os.getenv("AZURE_OPENAI_CHAT_KEY", os.getenv("OPENAI_API_KEY", "")),
            base_url=os.getenv(
                "AZURE_OPENAI_CHAT_ENDPOINT", os.getenv("AZURE_OPENAI_ENDPOINT", "")
            ),
            api_version=os.getenv(
                "AZURE_OPENAI_CHAT_API_VERSION", os.getenv("OPENAI_API_VERSION", "")
            ),
            model=os.getenv("OPENAI_CHAT_MODEL", "gpt-4.1-nano"),
        )

    return ModelConfig(
        provider=provider,
        api_key=os.getenv("DEEPSEEK_API_KEY", os.getenv("OPENAI_API_KEY", "")),
        base_url=os.getenv("OPENAI_BASE_URL", "https://api.deepseek.com"),
        model=os.getenv("OPENAI_CHAT_MODEL", "deepseek-v4-flash"),
    )


def create_embedding_config() -> Optional[ModelConfig]:
    api_key = os.getenv("EMBEDDING_API_KEY", os.getenv("AZURE_OPENAI_EMBED_KEY", ""))
    base_url = os.getenv(
        "EMBEDDING_BASE_URL",
        os.getenv("AZURE_OPENAI_EMBED_ENDPOINT", os.getenv("AZURE_OPENAI_ENDPOINT", "")),
    )
    model = os.getenv("OPENAI_EMBED_MODEL", "")
    if not (api_key and base_url and model):
        return None

    return ModelConfig(
        provider=os.getenv("EMBEDDING_PROVIDER", "openai").strip().lower(),
        api_key=api_key,
        base_url=base_url,
        api_version=os.getenv(
            "AZURE_OPENAI_EMBED_API_VERSION", os.getenv("OPENAI_API_VERSION", "")
        ),
        model=model,
    )


@dataclass
class Settings:
    """Configuration values for the PSA AI backend."""

    chat: ModelConfig = field(default_factory=create_chat_config)
    embedding: Optional[ModelConfig] = field(default_factory=create_embedding_config)
    rag_source_path: Path = field(
        default_factory=lambda: Path(
            os.getenv(
                "CHATBOT_SOURCE_PATH",
                DEFAULT_RAG_SOURCE,
            )
        )
    )
    data_dir: Path = field(
        default_factory=lambda: Path(
            os.getenv(
                "DATA_DIR",
                DEFAULT_DATA_DIR,
            )
        )
    )
    prompt_dir: Path = field(
        default_factory=lambda: Path(
            os.getenv(
                "PROMPT_DIR",
                DEFAULT_PROMPT_DIR,
            )
        )
    )
    rag_top_k: int = field(
        default_factory=lambda: int(os.getenv("CHATBOT_TOP_K", "3"))
    )
    rag_chunk_size: int = field(
        default_factory=lambda: int(os.getenv("CHATBOT_CHUNK_SIZE", "1000"))
    )
    rag_chunk_overlap: int = field(
        default_factory=lambda: int(os.getenv("CHATBOT_CHUNK_OVERLAP", "200"))
    )


def get_settings() -> Settings:
    """Factory that returns path-validated settings.

    Model credentials are validated when the AI client is created so the
    app can still boot and answer health checks/static catalogue requests.
    """
    settings = Settings()

    if not settings.rag_source_path.exists():
        raise RuntimeError(
            f"Expected knowledge base at {settings.rag_source_path!s}."
        )
    if not settings.prompt_dir.exists():
        raise RuntimeError(
            f"Expected prompt directory at {settings.prompt_dir!s}."
        )
    if not settings.data_dir.exists():
        raise RuntimeError(
            f"Expected data directory at {settings.data_dir!s}."
        )
    return settings
