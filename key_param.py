"""Read credentials from local environment variables, not from GitHub."""

import os
from dotenv import load_dotenv

load_dotenv()

mongodb_uri = os.getenv("MONGODB_URI", "")
openai_api_key = os.getenv("OPENAI_API_KEY", "")
voyage_api_key = os.getenv("VOYAGE_API_KEY", "")

if not mongodb_uri or not openai_api_key:
    raise RuntimeError("Set MONGODB_URI and OPENAI_API_KEY in your local .env file.")
