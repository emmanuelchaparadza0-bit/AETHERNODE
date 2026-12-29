"""Read private credentials from local environment variables."""

import os
from dotenv import load_dotenv

load_dotenv()

mongodb_uri = os.getenv("MONGODB_URI", "")
openai_api_key = os.getenv("OPENAI_API_KEY", "")

if not mongodb_uri or not openai_api_key:
    raise RuntimeError("Set MONGODB_URI and OPENAI_API_KEY in your local .env file.")
