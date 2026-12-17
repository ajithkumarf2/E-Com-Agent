from functools import lru_cache
from google import genai
from app.config import settings


@lru_cache(maxsize=1)
def _client():
    if not settings.gemini_api_key:
        raise RuntimeError('GEMINI_API_KEY is required')
    return genai.Client(api_key=settings.gemini_api_key)


def respond(system, question):
    interaction = _client().interactions.create(
        model=settings.gemini_chat_model,
        system_instruction=system,
        input=question,
        generation_config={'temperature': 0},
        store=False,
    )
    return (interaction.output_text or '').strip()
