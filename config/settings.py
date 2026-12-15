import os

from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = "Self-Correcting Research Assistant"

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

    MODEL_REASONING: str = "openai/gpt-oss-120b"
    MODEL_FAST: str = "openai/gpt-oss-20b"

    CHROMA_PERSIST_DIR: str = "./data/chroma_db"
    COLLECTION_NAME: str = "research_docs"
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50

    MAX_RETRY_LOOPS: int = 3
    MAX_HALLUCINATION_RETRIES: int = 2


settings = Settings()
