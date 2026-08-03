import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from config import LLM_MODEL

# Cargar variables de entorno
load_dotenv()

# Obtener la API Key
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    raise ValueError(
        "No se encontró OPENROUTER_API_KEY en el archivo .env"
    )


def get_llm():
    """
    Crea y devuelve la instancia del modelo alojado en OpenRouter.
    """

    return ChatOpenAI(
        model=LLM_MODEL,
        api_key=OPENROUTER_API_KEY,
        base_url="https://openrouter.ai/api/v1",
        temperature=0,
    )


# Crear una única instancia del modelo
llm = get_llm()


def generate_response(prompt: str) -> str:
    """
    Envía un prompt al modelo y devuelve únicamente el texto generado.

    Args:
        prompt (str): Instrucción o consulta enviada al modelo.

    Returns:
        str: Respuesta generada por el modelo.
    """

    try:
        response = llm.invoke(prompt)
        return response.content

    except Exception as e:
        raise RuntimeError(
            f"Error al comunicarse con OpenRouter: {e}"
        ) from e