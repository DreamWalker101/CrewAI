import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Gemini API configuration
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY")

# CrewAI configuration
CREW_AI_VERBOSE = True
