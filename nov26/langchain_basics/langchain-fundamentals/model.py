from dotenv import load_dotenv
import os
from langchain.chat_models import init_chat_model

load_dotenv()

provider = os.getenv("MODEL_PROVIDER")
model_name = os.getenv("MODEL_NAME")

if not provider or not model_name:
    raise RuntimeError(
        "MODEL_PROVIDER and MODEL_NAME must be configured in your .env file."
    )

llm = init_chat_model(f"{provider}:{model_name}")