import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()


class GeminiClient:
    """
    Shared Gemini LLM client used by all SDLC agents.
    """

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.5-flash-lite",
        )

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY is not configured. "
                "Add it to the .env file."
            )
        print(f"Gemini model being used: {model}")
        self.model_name = model

        self.llm = ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
    )

    def invoke(self, prompt: str) -> str:
        """
        Send a prompt to Gemini and return the text response.
        """
        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty.")

        response = self.llm.invoke(prompt)
        content = response.content

        # 1. Handle common case: content is a direct string
        if isinstance(content, str):
            return content

        # 2. Handle edge case: content is returned as a list of dicts/blocks
        if isinstance(content, list):
            text_parts = []
            for item in content:
                if isinstance(item, dict):
                    # Only grab the actual 'text' key, ignoring 'extras' or 'signature'
                    if item.get("type") == "text":
                        text_parts.append(item.get("text", ""))
                elif isinstance(item, str):
                    text_parts.append(item)
            return "".join(text_parts)

        return str(content)
