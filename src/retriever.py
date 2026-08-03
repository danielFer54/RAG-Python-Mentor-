from langchain_chroma import Chroma

from config import VECTOR_DB_PATH, TOP_K
from src.embeddings import get_embeddings


def get_vector_store():
    """
    Carga la base vectorial existente.
    """

    embeddings = get_embeddings()

    vector_store = Chroma(
        collection_name="python_knowledge",
        persist_directory=str(VECTOR_DB_PATH),
        embedding_function=embeddings
    )

    return vector_store


def retrieve_documents(query: str, k: int = TOP_K):
    """
    Busca los fragmentos más relevantes para una consulta.
    """

    vector_store = get_vector_store()

    results = vector_store.similarity_search_with_score(
        query,
        k=k
    )

    return results