"""
Ingestão dos textos legais.

Baixa os textos oficiais da CLT e do CDC do site do Planalto, remove HTML
e salva como texto puro em ``data/raw/``.

Status: STUB — implementação completa na semana 2.

Uso planejado:
    python -m src.ingest
"""

from __future__ import annotations

from pathlib import Path

# URLs oficiais — textos consolidados e atualizados pelo governo federal
SOURCES = {
    "clt": "https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm",
    "cdc": "https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm",
}

OUTPUT_DIR = Path(__file__).parents[1] / "data" / "raw"


def fetch(url: str) -> str:
    """Baixa o HTML de uma URL e retorna o texto bruto."""
    raise NotImplementedError("A ser implementado na semana 2.")


def clean(html: str) -> str:
    """Remove HTML, normaliza espaços, preserva quebras semânticas."""
    raise NotImplementedError("A ser implementado na semana 2.")


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for name, url in SOURCES.items():
        print(f"[ingest] Baixando {name.upper()} de {url}...")
        # html = fetch(url)
        # text = clean(html)
        # (OUTPUT_DIR / f"{name}.txt").write_text(text, encoding="utf-8")
        print(f"[ingest] (stub) {name} ainda não implementado")


if __name__ == "__main__":
    main()
