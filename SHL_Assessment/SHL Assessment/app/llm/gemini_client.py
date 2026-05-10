from app.config import get_settings


class GeminiClient:
    def __init__(self):
        self.settings = get_settings()

    def is_configured(self) -> bool:
        return bool(self.settings.gemini_api_key)

    def generate(self, prompt: str) -> str | None:
        if not self.is_configured():
            return None

        try:
            import google.generativeai as genai
        except ImportError:
            return None

        genai.configure(api_key=self.settings.gemini_api_key)
        model = genai.GenerativeModel(self.settings.gemini_model)
        response = model.generate_content(prompt)
        return getattr(response, "text", None)

