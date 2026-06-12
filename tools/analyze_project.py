from typing import Dict, Optional
from agency_swarm import BaseTool
from pydantic import Field

class AnalyzeProjectRequirements(BaseTool):
    empresa_nome: str = Field(..., description="Nome da Empresa")
    nicho_mercado: str = Field(..., description="Nicho de Mercado")
    cor_primary: str = Field(..., description="Cor Primária")
    cor_primary_dark: str = Field(..., description="Cor Primária Dark")
    cor_primary_light: str = Field(..., description="Cor Primária Light")
    cor_accent: str = Field(..., description="Cor Accent")
    fonte_primaria: str = Field(..., description="Fonte Primária (Google Fonts)")
    fonte_secundaria: str = Field(..., description="Fonte Secundária (Google Fonts)")
    admin_username: str = Field(..., description="Admin Username")
    admin_email: str = Field(..., description="Admin Email")
    admin_password: str = Field(..., description="Admin Password")
    endereco: str = Field(..., description="Endereço da Matriz")
    cidade: str = Field(..., description="Cidade da Matriz")
    estado: str = Field(..., description="Estado da Matriz")
    cep: str = Field(..., description="CEP da Matriz")
    telefone: str = Field(..., description="Telefone Fixo")
    whatsapp: str = Field(..., description="WhatsApp")
    email_contato: str = Field(..., description="Email de Contato")
    horario_funcionamento: str = Field(..., description="Horário de Funcionamento")
    link_google_maps_iframe: str = Field(..., description="Iframe SRC do Google Maps")
    link_rota_google_maps: str = Field(..., description="Link de Rota do Google Maps")

    class ToolConfig:
        name = "analyze_project"
        description = (
            "Processa os dados comerciais da nova empresa para o modelo "
            "White Label Institucional e salva no shared_state."
        )
        one_call_at_a_time = True

    def run(self) -> str:
        """
        Recebe os dados comerciais da UI e os processa, formatando para o modelo White Label.
        """
        if self.context.get("project_analysis", None) is not None:
            raise ValueError("Análise já existe. Não chame AnalyzeProjectRequirements duas vezes.")

        analysis_data: Dict = {
            "empresa_nome": self.empresa_nome,
            "nicho_mercado": self.nicho_mercado,
            "design": {
                "cor_primary": self.cor_primary,
                "cor_primary_dark": self.cor_primary_dark,
                "cor_primary_light": self.cor_primary_light,
                "cor_accent": self.cor_accent,
                "fonte_primaria": self.fonte_primaria,
                "fonte_secundaria": self.fonte_secundaria,
            },
            "superuser": {
                "admin_username": self.admin_username,
                "admin_email": self.admin_email,
                "admin_password": self.admin_password,
            },
            "matriz": {
                "endereco": self.endereco,
                "cidade": self.cidade,
                "estado": self.estado,
                "cep": self.cep,
                "telefone": self.telefone,
                "whatsapp": self.whatsapp,
                "email_contato": self.email_contato,
                "horario_funcionamento": self.horario_funcionamento,
                "link_google_maps_iframe": self.link_google_maps_iframe,
                "link_rota_google_maps": self.link_rota_google_maps,
            }
        }

        self.context.set("project_analysis", analysis_data)

        markdown_summary = f"""
# Análise Inicial – {self.empresa_nome} (White Label)

## 1. Dados Comerciais
- **Empresa:** {self.empresa_nome}
- **Nicho de Mercado:** {self.nicho_mercado}

## 2. Design System
- **Cores:**
  - Primária: `{self.cor_primary}`
  - Primária Dark: `{self.cor_primary_dark}`
  - Primária Light: `{self.cor_primary_light}`
  - Secundária (Accent): `{self.cor_accent}`
- **Tipografia:** `{self.fonte_primaria}` (Títulos) / `{self.fonte_secundaria}` (Textos)

## 3. Matriz (Contato e Endereço)
- **Local:** {self.endereco}, {self.cidade}/{self.estado} - {self.cep}
- **Contatos:** {self.telefone} | {self.whatsapp}
- **Email:** {self.email_contato}
- **Horário:** {self.horario_funcionamento}

*Dados validados com sucesso e prontos para geração da Especificação Técnica completa.*
"""
        return markdown_summary.strip()