from google import genai
from google.genai import types
from PIL import Image
from typing import Union, Optional
from src.config import AI_API_KEY, VerificationReport

class AiEngine:
    def __init__(self):
        # Implicitly reads AI_API_KEY from env vars via the native AI SDK
        if not AI_API_KEY:
            raise RuntimeError("SDK Configuration Missing. Make sure AI_API_KEY, GOOGLE_API_KEY, or GEMINI_API_KEY is exported correctly.")

        self.client = genai.Client(api_key=AI_API_KEY)
        self.model_name = "gemini-2.5-flash"

    def analyze_content(self, data_input: Union[str, Image.Image]) -> VerificationReport:
        """Sends data payloads (Text or Image) to the AI model and parses the structured response."""
        
        system_instruction = (
            "You are an elite, non-partisan media literacy expert who trains students to analyze news critically. "
            "Examine the input data for factual patterns, logical consistency, and rhetorical manipulation. "
            "You MUST fulfill the structural requirements outlined in the requested JSON response schema."
        )

        # Build contents parameter dynamically based on data type
        contents = []
        if isinstance(data_input, Image.Image):
            contents.append(data_input)
            contents.append("Analyze this screenshot image containing text/news claims for misinformation.")
        else:
            contents.append(f"Analyze the following textual content for misinformation:\n\n{data_input}")

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.1,  # Kept minimal to force logical inference over creative text
                    response_mime_type="application/json",
                    response_schema=VerificationReport,  # Pass down Pydantic structure directly
                )
            )
            # The SDK automatically handles conversions; return the validated schema output object
            return response.parsed
        except Exception as e:
            raise RuntimeError(f"AI API Engine Exception: {str(e)}")