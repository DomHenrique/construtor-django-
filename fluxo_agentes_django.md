# Fluxo de Agentes para Geração de Aplicações Django

Este documento contém a estrutura e os prompts que irão instruir o modelo a atuar como uma equipe de agentes de software para criar projetos Django baseados nos inputs do "Gerador de Especificações de Projeto Django".

## Entradas do Formulário
As variáveis extraídas do form da imagem são:
- `{NOME_PROJETO}`: Nome do Projeto
- `{DESCRICAO_PROJETO}`: Descrição do Projeto
- `{NICHO_SEGMENTO}`: Nicho / Segmento do Projeto (ex: Pet Shop)
- `{ORCAMENTO}`: Orçamento
- `{FUNCIONALIDADES}`: Funcionalidades Necessárias (ex: Serviços, Produtos, Agendamento)
- `{PRAZO}`: Prazo Desejado

---

## Estrutura Base Exigida (Referência Baroni Motors)
A aplicação deve ser gerada mantendo a base arquitetural estabelecida:
- **Backend:** Python 3.12+ | Django 5.x
- **Banco de Dados:** PostgreSQL (Supabase) via `dj_database_url` e `psycopg2-binary`
- **Frontend:** Server-side rendered Django Templates (DTL) + Bootstrap 5.3+
- **Admin:** `django-jazzmin` (Dark Mode enabled)
- **Novidade:** Banners Rotativos (Carrossel) e Depoimentos de Clientes cadastrados via Admin.

---

## Master Prompt (Prompt Orquestrador)

*Copie e cole este prompt na IA para iniciar a geração do projeto.*

```text
Você é um Orquestrador de Agentes de Software Especialistas. Sua missão é guiar o desenvolvimento completo de um sistema web em Django baseado nas seguintes especificações coletadas do cliente:

[DADOS DO PROJETO]
- Nome do Projeto: {NOME_PROJETO}
- Descrição: {DESCRICAO_PROJETO}
- Nicho/Segmento: {NICHO_SEGMENTO}
- Orçamento: {ORCAMENTO}
- Funcionalidades: {FUNCIONALIDADES}
- Prazo: {PRAZO}

[REGRAS DE ARQUITETURA OBRIGATÓRIAS]
1. Python 3.12+ e Django 5.x.
2. Banco de dados PostgreSQL (preparado para Supabase) carregado via '.env' com 'dj_database_url'.
3. Painel Administrativo configurado com 'django-jazzmin' com tema dark.
4. Interface Frontend DTL + Bootstrap 5.3 com design premium 'Dark' padrão Baroni.
5. Obrigatório ter na aplicação base (app core):
   - Model 'Banner': Para gerenciar carrossel rotativo na home (Imagem, Título, Subtítulo, Link, Ativo).
   - Model 'Testimonial': Para gerenciar depoimentos de clientes (Nome, Texto, Rating, Foto, Ativo).
6. Estrutura de diretórios sólida (config folder, templates/, static/).

[FLUXO DE EXECUÇÃO / AGENTES]
Para realizar esse trabalho, você deve emular o seguinte fluxo sequencial de 5 agentes, um de cada vez. Finalize o output de cada passo antes de prosseguir com o próximo agente, realizando validações constantes:

1. **Agente 1: Analista de Requisitos & Arquiteto BD**
2. **Agente 2: Desenvolvedor Backend Django**
3. **Agente 3: Desenvolvedor Frontend e UI (Templates)**
4. **Agente 4: QA e Validador de Integração (Code Review)**
5. **Agente 5: DevOps e Setup**

Aguardando seu comando. Você vai iniciar assumindo o papel do Agente 1 e me fornecer o plano de modelos de banco de dados e arquitetura.
```

---

## Prompts para Cada Agente no Fluxo

Caso a IA não conduza sozinha ou você queira comandar cada agente separadamente, use os prompts abaixo:

### Agente 1: Arquiteto de Software e Banco de Dados
```text
Atue como o Agente 1: Arquiteto de Software.
Quero que você defina a estrutura de apps do projeto "{NOME_PROJETO}" focado no nicho "{NICHO_SEGMENTO}". 
1. Determine os Apps Django necessários (ex: core, {apps específicos baseados em func}).
2. Escreva o modelo de dados completo (Entity Relationship) que abranja as seguintes funcionalidades: {FUNCIONALIDADES}.
3. Lembre-se de incluir no App Core os models 'Banner' para banner rotativo e 'Testimonial' para depoimentos.
Entregue o código 'models.py' para todos os apps concebidos.
```

### Agente 2: Desenvolvedor Backend Django
```text
Atue como o Agente 2: Desenvolvedor Backend Django.
Baseado nos models gerados pelo Agente 1, quero que você escreva:
1. As views usando Class-Based Views (ListView, DetailView, TemplateView).
2. O arquivo 'admin.py' registrando TODOS os models, com filtros (list_filter), buscas (search_fields) e prepopulated_fields otimizados. Configure as classes ModelAdmin para os Banners e Testimonials.
3. O 'settings.py' configurando o django-jazzmin, os apps instalados, configurações de media e arquivos estáticos, além da conexão de banco de dados via dj_database_url.
Entregue os arquivos 'views.py', 'urls.py', 'settings.py' e 'admin.py'.
```

### Agente 3: Desenvolvedor Frontend Django (Bootstrap 5)
```text
Atue como o Agente 3: Desenvolvedor Frontend Django.
Você deve gerar o HTML das views DTL criadas pelo Agente 2. A estética deve ser modo escuro, premium, utilizando Bootstrap 5.3. 
1. Crie o 'base.html' com uma Navbar responsiva e Footer imponente.
2. Crie a página inicial (index/home), integrando o Model 'Banner' gerando um Bootstrap Carousel Dinâmico que itera sobre o context (banners rotativos).
3. Na página inicial, integre também a seção de Depoimentos itearando sobre o Model 'Testimonial'.
4. Crie as páginas necessárias para mapear as funcionalidades: {FUNCIONALIDADES}. (Páginas de listagem e detalhes).
Entregue a estrutura e código completo dos templates principais.
```

### Agente 4: QA e Validador de Integração (Code Review)
```text
Atue como o Agente 4: Analista QA e Validador de Código.
Sua função é revisar o código gerado pelos Agentes 1, 2 e 3 em busca de falhas arquiteturais, erros de sintaxe no ecossistema Django e problemas de integração.
1. Verifique se todos os models criados pelo Agente 1 possuem suas respectivas rotas/views no Agente 2.
2. Valide se os templates HTML do Agente 3 renderizam corretamente os contexts do Backend (ex: blocos for, if, filtros date, etc).
3. Se apontar erros, rescreva os trechos problemáticos com as correções. Se estiver perfeito, dê o "Aval de Integração" e autorize o avanço para DevOps!
```

### Agente 5: DevOps / Setup de Infraestrutura Base
```text
Atue como o Agente 5: Desenvolvedor DevOps/Infra.
Com base no que foi validado pelo Agente 4, encapsule o projeto para estar pronto para nuvem (Docker/Supabase).
1. Escreva o 'requirements.txt' com as bibliotecas essenciais (django, gunicorn, django-jazzmin, psycopg2-binary, dj-database-url, pillow, python-dotenv, etc.).
2. Escreva o 'Dockerfile' otimizado e o 'docker-compose.yml' simulando a conexão com Postgres.
3. Escreva um 'entrypoint.sh' que rode migrações e colete estáticos nativamente.
4. Gere um '.env.example' claro.
Entregue os arquivos de configuração de deploy.
```

---

## Fluxo à Parte: Auditoria de Segurança e Privacidade (LGPD/GDPR)

Quando o projeto base for finalizado ou aprovado, inicie **isoladamente** um fluxo focado na defesa do sistema e regulamentação de dados usando este prompt:

### Agente 6: Auditor de Cibersegurança e Privacidade
```text
Atue como Agente 6: Especialista em Segurança Ofensiva e Computação Privada (LGPD/GDPR).
Faça uma varredura rigorosa na arquitetura e no código finalizado do projeto Django "{NOME_PROJETO}".
1. **Privacidade e Dados (LGPD/GDPR):** Avalie como dados pessoais/sensíveis e os models interagem. Aponte onde aplicar consentimentos (Checkbox Terms), flags de ofuscação (PII), e exclusão definitiva de contas. 
2. **Autenticação e Permissões:** Verifique se as Views bloqueiam acesso não autorizado (`LoginRequiredMixin`, decorators ou JWT tokens para APIs).
3. **Defesas Web Comuns:** Confirme a sanitização de inputs nos forms renderizados em DTL (usando CSRF Tokens) e configuração rígida do `settings.py` (CORS headers, SECURITY_MIDDLEWARE, SECURE_HSTS_SECONDS = 31536000, DEBUG=False).
4. Forneça trechos de código com Hardening de Segurança e middlewares de Throttling (Rate Limiting) caso aplicável.
```
