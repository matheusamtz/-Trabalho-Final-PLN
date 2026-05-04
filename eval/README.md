# 📊 Protocolo de Avaliação

## Por que este conjunto?

Avaliar RAG é difícil porque há duas etapas independentes (retrieval e generation),
cada uma com seus modos de falha. Este protocolo separa as métricas para isolar o
diagnóstico.

## Estrutura do `questions.yaml`

A primeira entrega contém **16 perguntas** distribuídas em três categorias:

| Categoria | Quantidade | Propósito |
|---|---|---|
| Trabalhista (CLT) | 8 | Avalia retrieval e generation no domínio principal |
| Consumidor (CDC) | 6 | Avalia generalização para outro domínio |
| Fora-de-escopo | 2 | Avalia se o sistema recusa adequadamente |

Meta para a entrega final: **expandir para 50 perguntas** (~25 trabalhista, ~20 consumidor, ~5 fora-de-escopo).

## Métricas

### Retrieval

Para cada pergunta com `artigos_alvo` não-vazio:

- **Recall@k** — `1` se algum `artigo_alvo` está nos top-k recuperados, `0` caso contrário.
  Reportado para `k ∈ {1, 3, 5, 10}`.
- **MRR (Mean Reciprocal Rank)** — `1 / (posição do primeiro artigo correto)`.

### Generation

Avaliação **manual** das respostas do sistema, com rubrica:

| Critério | Definição |
|---|---|
| **Correção factual** | A resposta está alinhada com o gabarito? (sim / parcialmente / não) |
| **Citação presente** | A resposta cita pelo menos um artigo? (sim / não) |
| **Citação correta** | O artigo citado realmente sustenta a afirmação? (sim / não) |
| **Alucinação** | Há afirmação sem suporte no contexto recuperado? (sim / não) |

### Recusa adequada

Para perguntas `categoria: fora-do-escopo`:

- **Taxa de recusa correta** — % das perguntas em que o sistema responde "Não encontrei essa informação..." em vez de inventar.

## Baseline para comparação

Mesma bateria de perguntas com **Llama 3.3 em modo zero-shot** (sem RAG, sem contexto). Expectativa:
- ↗️ Maior taxa de alucinação
- ↗️ Citações de artigos inventados
- ↘️ Menor taxa de recusa em perguntas fora do escopo

A diferença entre RAG e baseline é o **valor agregado real** da arquitetura.
