from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import CHUNK_SIZE, CHUNK_OVERLAP


def split_documents(documents):
    """
    Divide los documentos en fragmentos más pequeños
    para facilitar la búsqueda semántica.

    El orden de los separadores está pensado para
    conservar, en la medida de lo posible, la
    estructura de documentos Markdown, texto plano
    y PDFs.
    """

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=[
            # Markdown
            "\n# ",
            "\n## ",
            "\n### ",
            "\n#### ",
            "\n##### ",
            "\n###### ",

            # Bloques de código Markdown
            "\n```",

            # Separadores generales
            "\n\n",
            "\n",

            # Puntuación
            ". ",
            "? ",
            "! ",
            "; ",
            ": ",

            # Espacios
            " ",

            # Último recurso
            ""
        ],

        keep_separator=True,
        is_separator_regex=False
    )

    chunks = text_splitter.split_documents(documents)

    print(f"Fragmentos generados: {len(chunks)}")

    return chunks