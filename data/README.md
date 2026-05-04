# 📂 Dados — Corpus Legal

Este diretório armazena os textos legais brutos que alimentam o sistema RAG.
**Os arquivos não são versionados** (ver `.gitignore`); rode o script de ingestão
para baixá-los.

## Fontes

Todos os textos vêm do Portal da Legislação do Planalto, que oferece os textos
oficiais e atualizados das leis federais brasileiras em formato HTML público.

| Lei | URL oficial |
|---|---|
| **CLT** — Decreto-Lei 5.452/1943 | https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm |
| **CDC** — Lei 8.078/1990 | https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm |

## Como baixar

```bash
python -m src.ingest
```

O script salva os textos limpos em `data/raw/`:

```
data/raw/
├── clt.txt
├── cdc.txt
└── metadata.json   ← URLs, datas de coleta, hashes
```

## Considerações sobre licença

Os textos legais brasileiros estão em **domínio público** (Lei 9.610/98, Art. 8º,
inc. IV — textos oficiais não são objeto de proteção autoral). Podemos usar,
redistribuir e processar livremente para fins acadêmicos e comerciais.
