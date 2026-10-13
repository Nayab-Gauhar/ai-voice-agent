from pathlib import Path
import os
from dotenv import load_dotenv
load_dotenv()
BASE_DIR = Path(__file__).resolve().parent #src/ai_voice_agent
PROJECT_ROOT = BASE_DIR.parents[1] #ai-voice-agent
SECRETS_DIR = PROJECT_ROOT / "secrets"
#model define hoga
MODEL="nvidia/nemotron-3.5-lightning:free"

class Settings:
    #API Keys rahingy yahan par:
    DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY","")
    SARVAM_API_KEY = os.getenv("SARVAM_API_KEY","")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY","")
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY","")

    #Credentials ke paths ke liye gmail wala

    CREDENTIALS_PATH = Path(os.getenv("GMAIL_CREDENTIALS_PATH",SECRETS_DIR / "credentials.json"))
    TOKEN_PATH = Path(os.getenv("GMAIL_TOKEN_PATH",SECRETS_DIR / "token.json"))


settings = Settings()

# print(BASE_DIR)

# print(PROJECT_ROOT)

# print(SECRETS_DIR)