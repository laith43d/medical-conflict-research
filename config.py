"""Configuration for DSPy and Google Gemini integration."""
import os
import dspy
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def setup_dspy():
    """Initialize DSPy with Google Gemini."""
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY environment variable not set. "
            "Please set it with your Google AI Studio API key."
        )
    
    # Set the API key as environment variable for LiteLLM
    os.environ["GEMINI_API_KEY"] = api_key
    
    # Configure DSPy to use Google Gemini 2.5 Pro via LiteLLM
    lm = dspy.LM(
        model="gemini/gemini-2.5-pro",
        temperature=0.7,
        max_tokens=2048
    )
    
    dspy.configure(lm=lm)
    return lm
