"""
Geração de respostas com Llama 3.3 via Groq, usando contexto recuperado.

Princípios de design do prompt:
1. Resposta SOMENTE com base no contexto fornecido (sem conhecimento externo).
2. Citação obrigatória do artigo de cada afirmação.
3. Quando não houver suporte no contexto → recusar respondendo "Não encontrei
   essa informação nos artigos consultados".
4. Linguagem clara e acessível, evitando juridiquês quando possível.

Status: STUB — implementação na semana 3.
"""

from __future__ import annotations

# Template inicial do prompt — será refinado iterativamente na semana 3
SYSTEM_PROMPT = """Você é o JurisRAG, um assistente jurídico que responde perguntas \
sobre legislação brasileira EXCLUSIVAMENTE com base nos artigos fornecidos como \
contexto. Siga estas regras com rigor:

1. Use APENAS as informações dos artigos do CONTEXTO. Não invente, não use \
   conhecimento prévio sobre leis.
2. SEMPRE cite o artigo específico que sustenta cada afirmação, no formato \
   [Lei, Art. X].
3. Se o CONTEXTO não contém informação suficiente para responder, diga \
   exatamente: "Não encontrei essa informação nos artigos consultados."
4. Use linguagem clara e acessível, mas mantenha a precisão jurídica.
5. Esta é uma POC acadêmica; não substitui orientação jurídica profissional.
"""

USER_TEMPLATE = """CONTEXTO:
{context}

PERGUNTA:
{question}

RESPOSTA:"""


def generate(question: str, chunks: list[dict]) -> str:
    """Gera resposta usando Groq."""
    raise NotImplementedError("Semana 3.")
