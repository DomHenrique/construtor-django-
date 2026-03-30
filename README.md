# Construtor Django 🚀

Uma ferramenta baseada em IA e Streamlit para atuar como Orquestrador de Especificações e Arquitetura de Software para projetos **Django**.

## 🎯 Objetivo
Analisar as necessidades de negócios do cliente (Nicho, Funcionalidades, Escopo de Orçamento) e gerar de forma inteligente uma estrutura arquitetural refinada (indicando os Apps do Django, os modelos do banco de dados e as tecnologias envolvidas), pronta para ser entregue a uma equipe de agentes de Inteligência Artificial.

## 🛠 Bibliotecas e Stack
- **Python 3.12+**
- **Streamlit** (Frontend / Interface)
- **Agency Swarm** (Orquestração de Agentes)
- **LangSmith** (Rastreabilidade e Tracking)
- **Pydantic** (Validação de Dados)
- **Tiktoken** (Contagem de Tokens)

## 📦 Como Usar
1. Faça o clone do projeto
2. Crie e ative uma virtualenv (`python -m venv .venv && source .venv/bin/activate`)
3. Instale as dependências: `pip install -r requirements.txt`
4. Crie o arquivo `.env` com suas chaves de API (`OPENAI_API_KEY`, `LANGSMITH_API_KEY`)
5. Rode a aplicação:
```bash
streamlit run main.py
```
