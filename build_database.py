import time
import shutil

from langchain_chroma import Chroma

from config import DATA_PATH, VECTOR_DB_PATH
from src.loader import load_documents
from src.splitter import split_documents
from src.embeddings import get_embeddings


def build_vector_database():

    inicio = time.time()

    print("====================================")
    print("   CONSTRUYENDO BASE VECTORIAL")
    print("====================================")


    # Limpiar base anterior

    if VECTOR_DB_PATH.exists():

        print("\nEliminando base vectorial anterior...")

        shutil.rmtree(VECTOR_DB_PATH)


    # 1. Cargar documentos

    print("\n[1/4] Cargando documentos...")

    documents = load_documents(DATA_PATH)

    print(
        f"Documentos cargados: {len(documents)}"
    )


    if not documents:

        raise ValueError(
            "No se encontraron documentos en data/"
        )


    # 2. Dividir documentos

    print("\n[2/4] Dividiendo documentos en chunks...")

    chunks = split_documents(documents)

    print(
        f"Chunks generados: {len(chunks)}"
    )


    # 3. Embeddings

    print("\n[3/4] Cargando modelo embeddings...")

    embeddings = get_embeddings()


    # 4. Crear Chroma

    print("\n[4/4] Creando base vectorial...")


    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(VECTOR_DB_PATH),
        collection_name="python_knowledge"
    )


    tiempo = time.time() - inicio


    print("\n====================================")
    print(" BASE VECTORIAL CREADA CORRECTAMENTE")
    print("====================================")

    print(
        f"Ubicación: {VECTOR_DB_PATH}"
    )

    print(
        f"Tiempo ejecución: {tiempo:.2f} segundos"
    )


    return vector_store



if __name__ == "__main__":

    build_vector_database()