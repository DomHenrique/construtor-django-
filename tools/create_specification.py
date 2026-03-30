from typing import List, Literal, Dict
from agency_swarm import BaseTool
from pydantic import Field

class CreateTechnicalSpecification(BaseTool):
    architecture_type: Literal["monolithic", "microservices", "serverless", "hybrid"] = Field(
        ...,
        description="Proposed architecture type"
    )
    core_technologies: str = Field(
        ...,
        description="Comma-separated list of main technologies and frameworks (e.g. 'Django, React, PostgreSQL')"
    )
    scalability_requirements: Literal["high", "medium", "low"] = Field(
        ...,
        description="Scalability needs"
    )
    data_sensitivity: Literal["low", "medium", "high"] = Field(
        "medium",
        description="How sensitive the data is from a security/compliance perspective"
    )
    hosting_strategy: Literal["single_cloud", "multi_cloud", "on_premise", "hybrid", "self_hosted_vps"] = Field(
        "single_cloud",
        description="Preferred hosting strategy"
    )

    class ToolConfig:
        name = "create_technical_spec"
        description = (
            "Builds a structured technical specification based on the existing "
            "project_analysis stored in shared_state and stores the result under "
            "'technical_specification'."
        )
        one_call_at_a_time = True

    def run(self) -> str:
        """
        Creates a structured technical specification using the project_analysis context.
        Stores a machine-friendly dict in shared_state and returns a markdown spec.
        """
        project_analysis = self.context.get("project_analysis", None)
        if project_analysis is None:
            raise ValueError(
                "No project_analysis found in shared_state. "
                "The CEO must call AnalyzeProjectRequirements before CreateTechnicalSpecification."
            )

        tech_list = [t.strip() for t in self.core_technologies.split(",") if t.strip()]

        spec_data: Dict = {
            "project_name": project_analysis["project_name"],
            "architecture_type": self.architecture_type,
            "core_technologies": tech_list,
            "scalability_requirements": self.scalability_requirements,
            "data_sensitivity": self.data_sensitivity,
            "hosting_strategy": self.hosting_strategy,
            "linked_analysis": project_analysis,  # Keep reference if needed
        }

        self.context.set("technical_specification", spec_data)

        markdown_spec = f"""
# Especificação Técnica Django – {project_analysis['project_name']}

## 1. Arquitetura
- **Tipo:** {self.architecture_type.capitalize()} (Recomendado Monolítico Modular com Django)
- **Hospedagem:** {self.hosting_strategy}
- **Escalabilidade:** {self.scalability_requirements.capitalize()}
- **Sensibilidade de Dados:** {self.data_sensitivity.capitalize()}

## 2. Tecnologias Core e Pacotes Django
{"".join(f"- {t}\n" for t in tech_list)}

**Pacotes Essenciais Recomendados:**
- `django-environ`: Gestão de variáveis de ambiente.
- `django-jazzmin`: Tema administrativo moderno e escuro.
- `psycopg2-binary`: Adaptador de banco PostgreSQL.
- `dj-database-url`: Parseamento simplificado de URLs de DB.
{"- `django-allauth`: Autenticação completa.\n" if "Autenticação de Usuários" in project_analysis.get('functionalities', []) else ""}
{"- `djangorestframework`: Criação de API REST.\n" if "API REST" in project_analysis.get('functionalities', []) else ""}

## 3. Contexto de Negócio ({project_analysis.get('niche', 'N/A')})
- **Complexidade Estimada:** {project_analysis.get('complexity', '').capitalize()} – {project_analysis.get('complexity_comment', '')}
- **Faixa de Orçamento:** {project_analysis.get('budget_range', '')}

## 4. Estrutura de Apps Sugerida
{"".join(f"- {app}\n" for app in project_analysis.get('django_apps', []))}

## 5. Plano de Estruturação
1. **Configuração Inicial:** Setup de ambiente virtual, pacotes base (`requirements.txt`), e configurações iniciais do Supabase.
2. **Modelagem de Dados:** Criação de Apps (`startapp`) e definição primária dos `models.py`. Criação das migrações iniciais.
3. **Módulo de Autenticação/Admin:** Configuração de superuser, ajuste de configurações do Jazzmin para doravante utilizar uma interface premium.
4. **Lógica Core:** Implementação das `views.py` (CBVs preferencialmente) ou Serializers do DRF.
5. **Integrações:** Setup de pagamentos, disparo de background tasks (Celery) ou recebimento via Webhooks.
6. **Testes e Deploy:** Homologação interna e testes do cliente no ambiente provisório.

## 6. Prazo Estimado
- **Desejado pelo Cliente:** {project_analysis.get('timeline', 'Não informado')}
"""
        return markdown_spec.strip()