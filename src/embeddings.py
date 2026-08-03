import torch

from langchain_huggingface import HuggingFaceEmbeddings

from config import EMBEDDING_MODEL


def get_embeddings():
    """
    Devuelve el modelo de embeddings utilizado
    para representar semánticamente los documentos.
    """

    device = "cuda" if torch.cuda.is_available() else "cpu"

    print(f"Modelo de embeddings: {EMBEDDING_MODEL}")
    print(f"Dispositivo: {device}")

    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={
            "device": device
        },
        encode_kwargs={
            "normalize_embeddings": True
        }
    )