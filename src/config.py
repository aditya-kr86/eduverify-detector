import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from typing import List

# Load environment variables from the .env file
load_dotenv()

# Explicit verification check
AI_API_KEY = os.getenv("AI_API_KEY") or os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")

class BiasAnalysis(BaseModel):
    bias_rating: str = Field(description="Rating of political or systemic bias: Left, Lean Left, Center, Lean Right, Right, or N/A.")
    justification: str = Field(description="Brief explanation of why this bias rating was assigned.")

class MisinformationFlag(BaseModel):
    flag_type: str = Field(description="Type of flag: e.g., Clickbait, Sensationalism, Unverified Claim, Fallacy, Fabricated Data.")
    target_text: str = Field(description="The specific phrase or sentence from the article causing the flag.")
    explanation: str = Field(description="Why this text is manipulative or highly suspicious.")

class VerificationReport(BaseModel):
    credibility_score: int = Field(description="An integer rating from 0 to 100 assessing overall journalistic reliability.")
    verdict: str = Field(description="A clean string verdict: 'Verified Safe', 'Lean Suspicious', 'High Misinformation Risk', or 'Satire/Opinion'.")
    educational_takeaway: str = Field(description="A concise teaching point tailored for a student on how to spot this trick next time.")
    bias: BiasAnalysis
    flags: List[MisinformationFlag] = Field(description="List of specific logical manipulation tactics found.")
    trustworthy_summary: List[str] = Field(description="Bullet-pointed, completely objective, non-biased summary of the core facts.")