# 🐍 RAG Python Mentor

## Descripción

**RAG Python Mentor** es un asistente basado en **Retrieval-Augmented Generation (RAG)** especializado en Python, Ciencia de Datos e Inteligencia Artificial.

El proyecto utiliza:

- **OpenRouter** como proveedor del modelo de lenguaje.
- **Google Gemma 4 26B A4B (Free)** como LLM (configurable).
- **ChromaDB** como base de datos vectorial.
- **Sentence Transformers** para generar embeddings.
- **LangChain** para orquestar el flujo RAG.
- **Streamlit** como interfaz web.

El asistente responde utilizando **únicamente la información contenida en la base de conocimiento**.

---

# Arquitectura

```text
Documentos (PDF / MD / TXT)
            │
            ▼
       loader.py
            │
            ▼
      splitter.py
            │
            ▼
     embeddings.py
            │
            ▼
         ChromaDB
            │
            ▼
      retriever.py
            │
            ▼
          rag.py
            │
            ▼
   Construcción del Prompt
            │
            ▼
          llm.py
            │
            ▼
 OpenRouter (Gemma 4)
            │
            ▼
        Streamlit
```

# Estructura

```text
RAG_Python_Mentor/
│
├── app.py
├── build_database.py
├── config.py
├── requirements.txt
├── .env
├── data/
│   ├── python/
│   ├── pandas/
│   ├── numpy/
│   └── ia/
├── vector_db/
└── src/
    ├── loader.py
    ├── splitter.py
    ├── embeddings.py
    ├── retriever.py
    ├── llm.py
    └── rag.py
```

# Instalación

```bash
git clone https://github.com/USUARIO/RAG_Python_Mentor.git
cd RAG_Python_Mentor
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

# Configuración

Crear un archivo `.env`

```env
OPENAI_API_KEY=sk-or-v1-xxxxxxxxxxxxxxxx
```

En `config.py`:

```python
LLM_MODEL="google/gemma-4-26b-a4b-it:free"
EMBEDDING_MODEL="paraphrase-multilingual-MiniLM-L12-v2"
TOP_K=3
```

# Base de conocimiento

Organiza los documentos por categorías:

```text
data/
├── python/
├── pandas/
├── numpy/
├── ia/
```

Formatos soportados:

- PDF
- Markdown (.md)
- TXT

Después de agregar o modificar documentos:

```bash
python build_database.py
```

# Ejecución

Prueba del retriever:

```bash
python test_retriever.py
```

Prueba del RAG:

```bash
python test_rag.py
```

Aplicación web:

```bash
streamlit run app.py
```

# Componentes
---------------------------------------------------------------
| Archivo            | Función                                |
|--------------------|----------------------------------------|
| app.py             | Interfaz Streamlit                     |
| build_database.py  | Construye ChromaDB                     |
| config.py          | Configuración global                   |
| loader.py          | Carga PDF, MD y TXT de forma recursiva |
| splitter.py        | Divide documentos en chunks            |
| embeddings.py      | Genera embeddings                      |
| retriever.py       | Recupera documentos                    |
| llm.py             | Comunicación con OpenRouter            |
| rag.py             | Flujo RAG completo                     |
---------------------------------------------------------------
# Flujo

1. El usuario realiza una pregunta.
2. El retriever busca los fragmentos más relevantes.
3. Se construye el contexto.
4. Se genera el prompt.
5. OpenRouter responde usando el contexto.
6. Streamlit muestra la respuesta y las fuentes.

# Buenas prácticas

- Reconstruye la base vectorial al modificar `data/`.
- No subas `.env` ni `vector_db` al repositorio.
- Organiza la documentación por categorías.
- Utiliza Markdown cuando sea posible.

# Solución de problemas

## No encuentra documentos

Ejecuta nuevamente:

```bash
python build_database.py
```

## Error de API

Verifica `OPENAI_API_KEY` en `.env`.

## Cambié el modelo de embeddings

Elimina `vector_db/` y reconstruye la base.

# Tecnologías

- Python
- Streamlit
- LangChain
- ChromaDB
- Sentence Transformers
- Hugging Face
- OpenRouter
- Google Gemma 4
- Markdown
- PyPDF

# Roadmap

- Historial de conversaciones.
- Memoria conversacional.
- Carga de documentos desde la interfaz.
- Soporte DOCX.
- Reranking.
- RAGAS.
- FastAPI.

# Autor

Proyecto desarrollado por **Daniel Fernando** como trabajo final del Diplomado en Inteligencia Artificial Generativa.
