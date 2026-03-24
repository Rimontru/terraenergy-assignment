from openai import OpenAI, OpenAIError
from app.core.config import settings
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class InsightService:
    def __init__(self) -> None:
        try:
            self.client = OpenAI(api_key=settings.openai_api_key)
        except Exception as e:
            logger.error(f"Failed to initialize OpenAI client: {e}")
            self.client = None

    def generate_insight(self, summary: str) -> Optional[str]:
        """
        Takes an article summary and generates a short insight using OpenAI API.
        Returns the insight as a string or None if generation fails.
        """
        if not summary:
            return None
            
        if not self.client or settings.openai_api_key == "dummy_key_for_testing":
            logger.warning("Using dummy API key or client not initialized. Returning mock insight.")
            return "Mock Insight: This article discusses important trends in energy."

        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert energy sector analyst. Provide a single-sentence short insight or key takeaway based on the provided article summary."},
                    {"role": "user", "content": f"Article summary: {summary}"}
                ],
                max_tokens=50,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except OpenAIError as e:
            logger.error(f"OpenAI API Error: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error generating insight: {e}")
            return None
