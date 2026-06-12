from typing import Dict, Literal
from agency_swarm import BaseTool
from pydantic import Field

class CreateTechnicalSpecification(BaseTool):
    architecture_type: Literal["monolithic", "microservices", "serverless", "hybrid"] = Field(
        "monolithic",
        description="Proposed architecture type"
    )
    core_technologies: str = Field(
        "Python, Django, Bootstrap 5, PostgreSQL",
        description="Comma-separated list of main technologies and frameworks"
    )
    scalability_requirements: Literal["high", "medium", "low"] = Field(
        "medium",
        description="Scalability needs"
    )
    data_sensitivity: Literal["low", "medium", "high"] = Field(
        "medium",
        description="Data sensitivity"
    )
    hosting_strategy: Literal["single_cloud", "multi_cloud", "on_premise", "hybrid", "self_hosted_vps"] = Field(
        "single_cloud",
        description="Preferred hosting strategy"
    )

    class ToolConfig:
        name = "create_technical_spec"
        description = (
            "Gera a especificação técnica final no modelo White Label Institucional "
            "completada com os dados do cliente."
        )
        one_call_at_a_time = True

    def run(self) -> str:
        """
        Creates a structured technical specification using the project_analysis context.
        """
        project_analysis = self.context.get("project_analysis", None)
        if project_analysis is None:
            raise ValueError(
                "Nenhum 'project_analysis' encontrado no shared_state. "
                "Execute AnalyzeProjectRequirements primeiro."
            )

        empresa_nome = project_analysis.get("empresa_nome", "[NOME_DA_EMPRESA]")
        nicho = project_analysis.get("nicho_mercado", "[NICHO]")
        
        design = project_analysis.get("design", {})
        superuser = project_analysis.get("superuser", {})
        matriz = project_analysis.get("matriz", {})

        spec_data: Dict = {
            "project_name": empresa_nome,
            "architecture_type": self.architecture_type,
            "core_technologies": self.core_technologies.split(","),
            "linked_analysis": project_analysis,
        }

        self.context.set("technical_specification", spec_data)

        markdown_spec = f"""
# 🚀 Spec-Driven Development: White Label Django Institucional
**Empresa Alvo:** {empresa_nome} | **Nicho:** {nicho}

Este documento é a especificação técnica (Spec) final gerada para construir um clone exato do sistema White Label com a parte comercial e design customizados para a nova empresa.

---

## 🏗️ 1. Arquitetura e Stack Tecnológica
- **Backend**: Django 6 + Python 3.12+
- **Banco de Dados**: PostgreSQL (Supabase) via `psycopg2-binary`
- **Storage**: Supabase Storage S3-compatible via `django-storages` e `boto3`
- **Painel Administrativo**: `django-jazzmin` (Dark Mode enabled)
- **Frontend**: HTML5 Semântico, Vanilla CSS (arquitetura BEM/isolada), e Bootstrap 5.3 via CDN.
- **Sem Frameworks JS Pesados**: Javascript puro quando necessário para UI.

---

## 🎨 2. Variáveis Comerciais e de Design (Aplicadas)

1. **Nome da Empresa**: `{empresa_nome}`
2. **Nicho de Mercado**: `{nicho}`
3. **Cores da Marca**:
   - `Primary`: `{design.get('cor_primary', '#dc6f00')}`
   - `Primary Dark`: `{design.get('cor_primary_dark', '#a15200')}`
   - `Primary Light`: `{design.get('cor_primary_light', '#ff9d3d')}`
   - `Accent`: `{design.get('cor_accent', '#0055ff')}`
4. **Tipografia**: `{design.get('fonte_primaria', 'Inter')}` e `{design.get('fonte_secundaria', 'Roboto')}`
5. **Dados do Superusuário**:
   - `Admin Username`: `{superuser.get('admin_username', 'admin')}`
   - `Admin Email`: `{superuser.get('admin_email', 'admin@empresa.com')}`
   - `Admin Password`: `{superuser.get('admin_password', '********')}`
6. **Dados da Primeira Unidade (Matriz)**:
   - `Endereço`: {matriz.get('endereco', '')}, {matriz.get('cidade', '')} - {matriz.get('estado', '')}, {matriz.get('cep', '')}
   - `Telefones`: Fixo: {matriz.get('telefone', '')} | WhatsApp: {matriz.get('whatsapp', '')}
   - `E-mail`: {matriz.get('email_contato', '')}
   - `Horário`: {matriz.get('horario_funcionamento', '')}
   - `Google Maps (Iframe)`: `{matriz.get('link_google_maps_iframe', '')}`
   - `Rota Google Maps`: `{matriz.get('link_rota_google_maps', '')}`

---

## ⚙️ 3. Passo a Passo de Implementação

### Fase 1: Infraestrutura na Cloud (Supabase via MCP)
1. Provisione um novo Projeto no Supabase com o nome `{empresa_nome}`.
2. Capture a URI de Conexão do PostgreSQL e salve no arquivo `.env`.
3. Crie um Bucket público (`{empresa_nome.lower().replace(' ', '-')}-media`).
4. Gere credenciais S3 compatíveis para o `django-storages`.

### Fase 2: Setup do Projeto Django
1. Inicie o projeto `django-admin startproject config .`.
2. Instale dependências: `django`, `django-jazzmin`, `django-storages`, `boto3`, `psycopg2-binary`, `pillow`, `python-dotenv`.
3. Configure o `settings.py` (Supabase DB e Storage).
4. Rode as migrations e crie o superusuário com os dados informados (`{superuser.get('admin_username', 'admin')}`).

### Fase 3: Aplicativo "Empresa" (Gestão de Filiais)
1. Crie o app `empresa` com o modelo `Unidade`.
2. O modelo deve ter: Nome, Endereço, Cidade, Estado, CEP, Telefone, Email, WhatsApp, Horários, Links do Maps e `is_matriz`.
3. Logo após as migrations, crie a Unidade Matriz no banco usando os dados da seção 2.

### Fase 4: Aplicativo "Core" (Gestão de Conteúdo e Catálogo)
1. Crie o app `core`.
2. Implemente os modelos relacionais: `Campaign`, `Banner`, `Category`, `Product`, `Testimonial`.

### Fase 5: O Painel Administrativo (Jazzmin + Custom Dashboard)
1. Configure `django-jazzmin` no tema dark, utilizando o nome `{empresa_nome}`.
2. Sobrescreva o template `templates/admin/index.html` injetando os 4 "Stats Cards" com Glassmorphism dark.

### Fase 6: O Frontend (Design System Isolado)
1. Em `static/css/design_system.css`, defina as variáveis `:root` com as cores definidas na seção 2.
2. Construa os templates `base.html`, `home.html`, `products.html` e `product_detail.html` consumindo os dados do backend e utilizando as cores primárias em botões e destaques.
3. Certifique-se de que a Home exibe os banners e depoimentos corretamente.

### Fase 7: Auditoria Final (A11y e Lighthouse)
1. Valide semântica rigorosa (H1 -> H2 -> H3).
2. Valide contraste WCAG AA+.
3. Botões isolados no mobile devem ter área de 48x48px.
4. Imagens com `loading="lazy"`, exceto o primeiro banner.

---
**Nota Final:** A IA de desenvolvimento agora deve usar este documento como o "Master Prompt" para gerar os códigos da aplicação.
"""
        return markdown_spec.strip()