from typing import List, Literal, Dict, Optional
from agency_swarm import BaseTool
from pydantic import Field

class AnalyzeProjectRequirements(BaseTool):
    project_name: str = Field(..., description="Name of the project")
    project_description: str = Field(..., description="Project description and goals")
    niche: str = Field(..., description="Niche or Segment of the project")
    functionalities: List[str] = Field(..., description="List of required functionalities")
    budget_range: Literal[
        "R$ 1k-R$ 2k",
        "R$ 2k-R$ 5k",
        "R$ 5k-R$ 10k",
        "R$ 10k+"
    ] = Field(..., description="Budget range for the project")
    timeline: str = Field(..., description="Expected timeline for the project")

    # Campos "profissionais" adicionais
    business_stage: Literal[
        "idea",
        "mvp",
        "growing",
        "established"
    ] = Field(
        "idea",
        description="Business maturity stage: idea, mvp, growing, or established"
    )
    risk_tolerance: Literal["low", "medium", "high"] = Field(
        "medium",
        description="How much risk the client is willing to accept"
    )
    extra_notes: Optional[str] = Field(
        None,
        description="Additional context or priorities (e.g. security, cost, speed-to-market)"
    )

    class ToolConfig:
        name = "analyze_project"
        description = (
            "Performs a structured strategic analysis of the project "
            "and stores the result in the shared_state under 'project_analysis'."
        )
        one_call_at_a_time = True

    def run(self) -> str:
        """
        Performs a deterministic, structured analysis and stores:
        - a machine-friendly dict in shared_state['project_analysis']
        - returns a human-friendly markdown summary
        """
        if self.context.get("project_analysis", None) is not None:
            raise ValueError(
                "Project analysis already exists. "
                "Do not call AnalyzeProjectRequirements twice for the same project."
            )

        # Avaliação de Complexidade para Projetos Django
        base_complexity = "low"
        if len(self.functionalities) >= 3:
            base_complexity = "medium"
        if "Multi-tenant" in self.functionalities or "Pagamentos/Assinaturas" in self.functionalities:
            base_complexity = "high"

        if self.business_stage in ["idea", "mvp"] and base_complexity == "high":
            complexity_comment = "Alta complexidade técnica com maturidade de produto em estágio inicial. Sugerimos focar no escopo mais simples primeiro."
        elif self.business_stage in ["growing", "established"] and base_complexity == "high":
            complexity_comment = "Alta complexidade, mas o negócio tem tração. Arquitetura em Django deve ser pensada para escalabilidade."
        else:
            complexity_comment = "Complexidade moderada, ideal para um MVP com Django."

        # Sugestões de Apps Django baseadas nas funcionalidades
        django_apps: List[str] = ["core (Comum/Base)", "users (Custom User Model)"]
        if "Pagamentos/Assinaturas" in self.functionalities:
            django_apps.append("payments (Integração Stripe/MercadoPago)")
        if "API REST" in self.functionalities:
            django_apps.append("api (Views e Serializers do DRF)")
        if "Multi-tenant" in self.functionalities:
            django_apps.append("tenants (Escopo de isolamento de clientes)")
        
        # Requisitos Adicionais
        requirements: List[str] = ["Integração com PostgreSQL via Supabase", "Segurança via variáveis de ambiente (.env)"]
        if "Tarefas em Background (Celery)" in self.functionalities:
            requirements.append("Celery com Redis para processamento assíncrono")
        if self.extra_notes:
            requirements.append("Considerações especiais: " + self.extra_notes)

        analysis_data: Dict = {
            "project_name": self.project_name,
            "niche": self.niche,
            "functionalities": self.functionalities,
            "budget_range": self.budget_range,
            "timeline": self.timeline,
            "business_stage": self.business_stage,
            "risk_tolerance": self.risk_tolerance,
            "complexity": base_complexity,
            "complexity_comment": complexity_comment,
            "django_apps": django_apps,
            "key_requirements": requirements,
            "raw_description": self.project_description,
        }

        self.context.set("project_analysis", analysis_data)

        markdown_summary = f"""
# Análise Estratégica do Projeto Django – {self.project_name}

## 1. Visão Geral do Projeto
- **Nicho/Segmento:** {self.niche}
- **Faixa de Orçamento:** {self.budget_range}
- **Prazo Esperado:** {self.timeline}
- **Estágio do Negócio:** {self.business_stage}

## 2. Avaliação de Complexidade
- **Nível de Complexidade:** {base_complexity.capitalize()}
- **Comentário:** {complexity_comment}

## 3. Funcionalidades Requeridas
{"".join(f"- {f}\\n" for f in self.functionalities)}

## 4. Arquitetura Django Sugerida
**Apps a Serem Criados:**
{"".join(f"- {app}\\n" for app in django_apps)}

**Requisitos e Infraestrutura:**
{"".join(f"- {req}\\n" for req in requirements)}

## 5. Notas da Descrição
{self.project_description}
"""
        return markdown_summary.strip()