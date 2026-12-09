
import os
from dotenv import load_dotenv
from pathlib import Path

# Find the .env file in the current project folder
env_path = Path(__file__).parent / ".env"

# Load environment variables
load_dotenv(dotenv_path=env_path)

# Get API key
api_key = os.getenv("GOOGLE_API_KEY")

if api_key:
    print("API Key loaded successfully!")
    print("API Key is available.")
else:
    print("API Key not found!")
    print("Check your .env file and API key name.")
    print("Looking for .env at:", env_path)
