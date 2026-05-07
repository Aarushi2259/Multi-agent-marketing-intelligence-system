"""
utils/llm.py — LLM Provider Switch

Set LLM_PROVIDER env var to swap the entire backend:
  - "groq"   → Uses Groq (default, fast inference with Llama models)
  - "openai"  → Uses OpenAI (GPT-4o-mini, GPT-4o, etc.)
"""

import os
from dotenv import load_dotenv

load_dotenv()


def get_llm(temperature: float = 0.7):
    """
    Returns a LangChain chat model based on the LLM_PROVIDER env var.

    Args:
        temperature: Sampling temperature for generation.

    Returns:
        A LangChain BaseChatModel instance.
    """
    provider = os.getenv("LLM_PROVIDER", "groq").strip().lower()

    if provider == "openai":
        from langchain_openai import ChatOpenAI

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY not set. Add it to your .env file."
            )
        return ChatOpenAI(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            api_key=api_key,
            temperature=temperature,
        )

    # Default: Groq (also handles "grok" typo gracefully)
    from langchain_groq import ChatGroq

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not set. Add it to your .env file."
        )
    return ChatGroq(
        model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
        api_key=api_key,
        temperature=temperature,
    )
