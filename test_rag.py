from src.rag import ask_question
from config import LLM_MODEL


print("================================")
print("🐍 RAG Python Mentor - Test")
print("================================")

print(f"\nModelo utilizado: {LLM_MODEL}")


question = input(
    "\nEscribe tu pregunta sobre Python: "
)


try:

    result = ask_question(question)


    print("\n================================")
    print("🤖 RESPUESTA")
    print("================================")

    print(result["answer"])


    print("\n================================")
    print("📚 FUENTES RECUPERADAS")
    print("================================")


    if result["sources"]:

        for i, source in enumerate(
            result["sources"],
            start=1
        ):

            print(f"\nFuente {i}")

            print(
                f"Documento: {source['source']}"
            )

            print(
                f"Página: {source['page']}"
            )

            print(
                f"Score: {source['score']:.4f}"
            )

    else:

        print(
            "No se recuperaron fuentes."
        )


    print("\n================================")
    print("🔎 CONTEXTO ENVIADO AL MODELO")
    print("================================")


    for i, chunk in enumerate(
        result["context"],
        start=1
    ):

        print(
            f"\n--- Fragmento {i} ---"
        )

        print(
            f"Documento: {chunk['source']}"
        )

        print(
            chunk["content"][:500],
            "..."
        )


except Exception as e:

    print("\n❌ Error ejecutando RAG")

    print(e)