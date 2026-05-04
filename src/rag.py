"""
Pipeline RAG ponta a ponta: pergunta → recuperação → geração → resposta.

Status: STUB — implementação na semana 3.

Uso planejado:
    python -m src.rag --pergunta "Tenho direito a férias proporcionais?"
"""

from __future__ import annotations

import argparse


def answer(question: str, k: int = 5) -> dict:
    """Pipeline completo: retrieve + generate."""
    raise NotImplementedError("Semana 3.")


def main() -> None:
    parser = argparse.ArgumentParser(description="JurisRAG CLI")
    parser.add_argument("--pergunta", required=True, help="Pergunta em linguagem natural")
    parser.add_argument("--k", type=int, default=5, help="Top-k chunks a recuperar")
    args = parser.parse_args()

    print(f"[rag] Pergunta: {args.pergunta}")
    print("[rag] Stub — implementação na semana 3")


if __name__ == "__main__":
    main()
