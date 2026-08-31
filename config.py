import os
from pathlib import Path

from dotenv import load_dotenv

# Cargar variables del archivo .env
load_dotenv()

# ===========================
# Rutas del proyecto
# ===========================

BASE_DIR = Path(__file__).parent

# Carpeta con los documentos
DATA_PATH = BASE_DIR / "data"

# Base de datos vectorial (Chroma)
VECTOR_DB_PATH = BASE_DIR / "vector_db"

# ===========================
# Modelos
# ===========================

# Modelo de embeddings
EMBEDDING_MODEL = "paraphrase-multilingual-MiniLM-L12-v2"

# Modelo LLM (OpenRouter)
LLM_MODEL = os.getenv(
    "LLM_MODEL",
    "nvidia/nemotron-3-ultra-550b-a55b:free"
)

# ===========================
# Configuración RAG
# ===========================

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Número de documentos recuperados
TOP_K = 3