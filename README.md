# 🏛️ JurisRAG — Assistente Jurídico via RAG sobre Legislação Brasileira

Link base de dados:https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm

> **POC de NLP** — Trabalho final da disciplina de NLP / LLM Agents
> Sistema de perguntas e respostas em linguagem natural sobre leis brasileiras,
> usando *Retrieval-Augmented Generation* (RAG) com citações obrigatórias.

---

## 📌 Motivação

O acesso à informação jurídica no Brasil é desigual: leitores leigos enfrentam textos
densos, vocabulário técnico e ausência de orientação confiável. Ao mesmo tempo, LLMs
genéricos como ChatGPT alucinam respostas jurídicas e não citam fontes — o que é
inaceitável em qualquer aplicação séria de Direito.

Este projeto investiga se um sistema **RAG (Retrieval-Augmented Generation)** sobre o
texto oficial das leis brasileiras consegue:

1. Responder perguntas em linguagem natural com base **exclusivamente** no texto da lei;
2. **Citar o artigo específico** que sustenta cada afirmação;
3. **Reconhecer quando não sabe** (recusar-se a inventar resposta);
4. Atingir taxa de alucinação significativamente inferior a um LLM em modo zero-shot.

> ⚠️ **Aviso:** este é um trabalho acadêmico (POC). Não substitui orientação jurídica
> profissional. As respostas servem apenas para fins educacionais e de pesquisa.

---

## 🎯 Escopo da POC

Para tornar o projeto entregável em ~4 semanas, restringimos o corpus a duas leis de
alto impacto cotidiano:

| Lei | Tamanho aprox. | Justificativa |
|---|---|---|
| **CLT** — Consolidação das Leis do Trabalho | ~150k tokens | Dúvidas trabalhistas são as mais frequentes em buscas jurídicas no Brasil |
| **CDC** — Código de Defesa do Consumidor | ~30k tokens | Dúvidas sobre compras, garantias, telefonia, planos de saúde |

Total: ~180k tokens, manejável em CPU comum, sem custos de API significativos.

---

## 🏗️ Arquitetura

```mermaid
flowchart LR
    A[Pergunta do usuário] --> B[Embedding da pergunta]
    B --> C[(ChromaDB<br/>vector store)]
    C --> D[Top-k chunks<br/>mais relevantes]
    D --> E[Prompt com<br/>contexto + instruções]
    E --> F[LLM<br/>Llama 3.3 via Groq]
    F --> G[Resposta + citações]

    H[Textos legais<br/>CLT, CDC] -.->|ingestão offline| I[Limpeza<br/>+ chunking por artigo]
    I -.->|embeddings| C

    style C fill:#fff4e6,stroke:#ff9800
    style F fill:#e3f2fd,stroke:#1976d2
    style G fill:#e8f5e9,stroke:#388e3c
```

### Componentes principais

- **Ingestão** (`src/ingest.py`) — baixa CLT e CDC do site do Planalto, limpa HTML.
- **Chunking** (`src/chunk.py`) — divide os textos em unidades semanticamente coesas (por artigo).
- **Embeddings** (`src/embed.py`) — gera vetores com `sentence-transformers` multilingual.
- **Retrieval** (`src/retrieve.py`) — busca top-k via ChromaDB.
- **Generation** (`src/generate.py`) — monta o prompt e chama Llama 3.3 via Groq.
- **Pipeline** (`src/rag.py`) — orquestra retrieval + generation.
- **Avaliação** (`eval/`) — conjunto de perguntas-padrão e métricas.
- **Demo** (`app.py`, fase final) — interface Streamlit.

---

## 📊 Plano de avaliação

### Métricas de Retrieval
- **Recall@k** (k=1, 3, 5) — em quantas vezes o artigo correto está entre os top-k recuperados.
- **MRR** (Mean Reciprocal Rank) — quão alto o artigo correto aparece no ranking.

### Métricas de Generation
- **Taxa de alucinação** (avaliação manual em 50 perguntas) — afirmações sem suporte no contexto recuperado.
- **Cobertura de citações** — % de respostas que citam pelo menos um artigo.
- **Taxa de recusa correta** — para perguntas fora do escopo, o sistema deve recusar-se a responder.

### Comparação (baseline)
- LLM em **modo zero-shot** (sem RAG) na mesma bateria de 50 perguntas → expectativa: alucinação muito mais alta, citações inventadas.

---

## 🗓️ Cronograma

| Semana | Período | Entregáveis |
|---|---|---|
| **1** | até 10/05 | ✅ Repo público, README, scripts stubs, conjunto inicial de perguntas, EDA do corpus |
| **2** | 11–17/05 | Pipeline de ingestão + chunking + embeddings + ChromaDB funcional |
| **3** | 18–24/05 | Generation com Groq, prompt engineering, primeiras 30 perguntas avaliadas |
| **4** | 25/05 em diante | Streamlit, avaliação completa, comparação com baseline zero-shot, relatório final |

---

## 🛠️ Stack técnica

| Categoria | Ferramenta | Motivo da escolha |
|---|---|---|
| Coleta | `requests`, `beautifulsoup4` | Os textos do Planalto são HTML simples |
| Embeddings | `sentence-transformers` (`paraphrase-multilingual-mpnet-base-v2`) | Multilingual, qualidade alta em pt-BR, roda em CPU |
| Vector store | `chromadb` | Leve, persiste em disco, sem servidor |
| LLM | Llama 3.3 70B via **Groq** | Inferência rápida e gratuita, já tenho chave |
| Orquestração | DIY (sem LangChain) | Mais transparente para fins didáticos |
| Avaliação | YAML + scripts próprios + opcional `ragas` | |
| Demo | `streamlit` | Setup mínimo |
| Notebooks | Jupyter / Google Colab | |

---

## 📁 Estrutura do repositório

```
rag-legislacao/
├── README.md                     ← este arquivo
├── requirements.txt
├── .gitignore
├── data/
│   ├── README.md                 ← origem dos textos legais
│   └── raw/                      ← (gitignored) textos baixados
├── src/
│   ├── __init__.py
│   ├── ingest.py                 ← coleta + limpeza
│   ├── chunk.py                  ← divisão em artigos
│   ├── embed.py                  ← embeddings + indexação
│   ├── retrieve.py               ← busca semântica
│   ├── generate.py               ← prompt + LLM
│   └── rag.py                    ← pipeline ponta a ponta
├── notebooks/
│   └── 01_explore_corpus.ipynb   ← EDA inicial
├── eval/
│   ├── questions.yaml            ← perguntas-padrão com gabarito
│   └── README.md                 ← protocolo de avaliação
└── reports/
    └── (relatórios + figuras)
```

---

## 🚀 Como rodar (parcial — em construção)

```bash
# 1. Clonar e instalar
git clone <repo>
cd rag-legislacao
pip install -r requirements.txt

# 2. Configurar chave Groq
export GROQ_API_KEY="sua_chave_aqui"

# 3. Ingerir corpus (será implementado na semana 2)
python -m src.ingest

# 4. Indexar (será implementado na semana 2)
python -m src.embed

# 5. Perguntar (será implementado na semana 3)
python -m src.rag --pergunta "Tenho direito a férias proporcionais se for demitido por justa causa?"
```

---

## 📚 Referências

1. Lewis et al. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. NeurIPS.
2. Reimers & Gurevych (2019). *Sentence-BERT*. EMNLP.
3. Es et al. (2023). *RAGAS: Automated Evaluation of Retrieval Augmented Generation*.
4. Documentação ChromaDB — https://docs.trychroma.com
5. Documentação Groq — https://console.groq.com/docs
6. Portal de legislação federal — https://www.planalto.gov.br

---

## 👤 Autoria

Trabalho final da disciplina de NLP / Agentes LLM — laboratório de IA.
Agradecimentos ao professor Julio Cesar dos Reis pelo material de referência.
