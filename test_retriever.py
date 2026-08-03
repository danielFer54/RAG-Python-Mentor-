from src.retriever import retrieve_documents


query = "¿Cuál es la diferencia entre una lista y una tupla?"

results = retrieve_documents(query)


print("\n====================================")
print("       RESULTADOS DE BÚSQUEDA")
print("====================================")


for i, (document, score) in enumerate(results, start=1):

    print(f"\nRESULTADO #{i}")
    print("------------------------------------")

    print("Score:", score)

    print("\nFuente:")
    print(document.metadata.get("source"))

    print("\nPágina:")
    print(document.metadata.get("page"))

    print("\nContenido:")
    print(document.page_content[:700])