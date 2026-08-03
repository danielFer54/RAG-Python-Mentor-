from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredMarkdownLoader,
)


def load_documents(data_path: Path):
    """
    Carga todos los documentos compatibles
    encontrados en la carpeta data y todas
    sus subcarpetas.

    Formatos soportados:
        - PDF (.pdf)
        - Texto (.txt)
        - Markdown (.md)
    """

    documents = []

    loaders = {
        ".pdf": PyPDFLoader,
        ".txt": TextLoader,
        ".md": UnstructuredMarkdownLoader,
    }

    print("\nBuscando documentos...\n")

    total_files = 0

    # Recorre recursivamente todas las subcarpetas
    for file_path in sorted(data_path.rglob("*")):

        if not file_path.is_file():
            continue

        extension = file_path.suffix.lower()

        if extension not in loaders:
            continue

        total_files += 1

        print(f"Cargando: {file_path.relative_to(data_path)}")

        try:

            if extension == ".txt":

                loader = TextLoader(
                    str(file_path),
                    encoding="utf-8"
                )

            else:

                loader = loaders[extension](
                    str(file_path)
                )

            docs = loader.load()

            # Enriquecer la metadata
            for doc in docs:

                # Ruta relativa:
                # python/listas.md
                doc.metadata["source"] = str(
                    file_path.relative_to(data_path)
                )

                # Categoría:
                # python
                doc.metadata["category"] = (
                    file_path.parent.name
                )

                # Nombre del archivo:
                # listas.md
                doc.metadata["filename"] = (
                    file_path.name
                )

            documents.extend(docs)

        except Exception as e:

            print(
                f"Error cargando "
                f"{file_path.name}: {e}"
            )

    print("\n====================================")
    print(f"Archivos encontrados : {total_files}")
    print(f"Documentos cargados  : {len(documents)}")
    print("====================================\n")

    return documents