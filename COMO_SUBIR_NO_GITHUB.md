# ⚡ COMO SUBIR NO GITHUB (passo a passo)

> Este arquivo é só pra você seguir antes de 10/05. **Pode deletar depois do primeiro commit.**

## 1. Criar o repositório no GitHub

1. Vá em https://github.com/new
2. **Repository name:** `jurisrag` (ou outro de sua preferência)
3. **Description:** `POC de NLP — Assistente jurídico via RAG sobre legislação brasileira (CLT + CDC)`
4. ✅ **Public** (a tarefa pede repo público)
5. ❌ NÃO marque "Add a README", "Add .gitignore" ou "Choose a license" — já temos.
6. Clique em **Create repository**

## 2. Subir os arquivos (terminal)

Copie esta pasta inteira pra onde você guarda projetos, abra terminal lá dentro e:

```bash
cd rag-legislacao

# Inicializa o repo local
git init
git branch -M main

# Configurar identidade (só primeira vez na máquina)
git config user.name "Seu Nome"
git config user.email "seu-email@exemplo.com"

# Adiciona tudo e faz o primeiro commit
git add .
git commit -m "Setup inicial: README, estrutura, stubs e EDA"

# Conecta com o GitHub (substitua SEU_USUARIO pelo seu username)
git remote add origin https://github.com/SEU_USUARIO/jurisrag.git
git push -u origin main
```

## 3. Verificar

Abra `https://github.com/SEU_USUARIO/jurisrag` e confira se aparece:

- ✅ README renderizado com o diagrama Mermaid (verifica a aba inicial)
- ✅ Estrutura de pastas: `src/`, `notebooks/`, `eval/`, `data/`, `reports/`
- ✅ `requirements.txt`
- ✅ `eval/questions.yaml` com 16 perguntas
- ✅ Notebook em `notebooks/01_explore_corpus.ipynb`

## 4. Compartilhar com o professor

Mande o link `https://github.com/SEU_USUARIO/jurisrag` no canal/email da disciplina.

---

## ⚠️ Antes de fazer commit — DELETE este arquivo

```bash
rm COMO_SUBIR_NO_GITHUB.md
```

Ele não precisa ir pro repo público (é só lembrete pra você).

---

## 🆘 Se algo der errado

**Erro `remote: Permission denied`:** seu GitHub pediu autenticação. Use:

```bash
# Crie um Personal Access Token em https://github.com/settings/tokens
# (selecione escopo "repo")
# Quando o git pedir senha, cole o token (não a senha do GitHub)
```

**Erro `nothing to commit`:** rode `git status`. Se estiver tudo "untracked", é porque
faltou `git add .` antes do commit.

**Erro de Mermaid não renderiza:** o GitHub renderiza Mermaid nativamente desde 2022,
não precisa de plugin. Se não aparecer, abra o README diretamente em
`https://github.com/SEU_USUARIO/jurisrag/blob/main/README.md`.
