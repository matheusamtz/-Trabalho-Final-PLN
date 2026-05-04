"""
Geração de embeddings e indexação no ChromaDB.

Modelo escolhido: ``paraphrase-multilingual-mpnet-base-v2``
- Multilingual (suporta pt-BR bem)
- 768 dimensões, ~1.1GB
- Roda em CPU (~50ms/chunk), aceitável para o tamanho do corpus

Status: STUB — implementação na semana 2.
"""

EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
COLLECTION_NAME = "jurisrag_v1"
PERSIST_DIR = "./chroma_db"


def main() -> None:
    print("[embed] Stub — semana 2")


if __name__ == "__main__":
    main()
