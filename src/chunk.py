"""
Divisão dos textos legais em chunks indexáveis.

Estratégia escolhida: **chunking por artigo**.

Justificativa: cada artigo de lei é uma unidade semanticamente coesa, com tamanho
geralmente entre 50 e 800 tokens — adequado para embeddings densos. Chunks por
janela deslizante seriam piores aqui porque cortariam regras no meio.

Status: STUB — implementação completa na semana 2.
"""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass
class Chunk:
    """Um chunk indexável com metadados para citação."""

    id: str               # ex: "clt_art_482"
    lei: str              # ex: "CLT"
    artigo: str           # ex: "Art. 482"
    paragrafo: str | None # ex: "Parágrafo único" ou None
    texto: str            # texto completo do artigo
    n_tokens: int


# Heurística regex para detectar início de artigo. Será refinada na semana 2.
ARTIGO_RE = re.compile(r"^\s*Art\.\s*\d+", re.MULTILINE)


def split_by_article(text: str, lei: str) -> list[Chunk]:
    """Divide um texto legal em chunks, um por artigo."""
    raise NotImplementedError("A ser implementado na semana 2.")


def main() -> None:
    print("[chunk] Stub — semana 2")


if __name__ == "__main__":
    main()
