import os
from dotenv import load_dotenv
import streamlit as st

from tools.analyze_project import AnalyzeProjectRequirements
from tools.create_specification import CreateTechnicalSpecification

from utils.tracking import (
    count_tokens,
    log_token_usage,
    compare_token_usage,
    client
)

# ==========================================================
# ⚙️ Inicialização
# ==========================================================
load_dotenv()

MODEL_NAME = "gpt-4o"

# ==========================================================
# 🧩 Funções auxiliares
# ==========================================================
def init_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "theme" not in st.session_state:
        st.session_state.theme = "dark" # Padrão escuro Premium

# ==========================================================
# 🚀 Aplicação Streamlit
# ==========================================================
def main():
    st.set_page_config(page_title="Gerador de Especificações Django", layout="wide")
    init_session_state()

    # ==========================================================
    # 🌓 TEMA LIGHT/DARK - INJEÇÃO CSS
    # ==========================================================
    if st.session_state.theme == "dark":
        st.markdown("""
        <style>
        /* Fundo geral e sidebar */
        .stApp { background-color: #0b0c10; }
        [data-testid="stSidebar"] { background-color: #1f2833; }
        
        /* Textos e Labels (Títulos, parágrafos, labels de input) */
        h1, h2, h3, h4, h5, h6, p, label, div[data-testid="stWidgetLabel"] p, .st-markdown { 
            color: #ffffff !important; 
        }
        
        /* Card do formulário */
        [data-testid="stForm"] { background-color: #1f2833; border: 1px solid #45a29e; }
        
        /* Inputs, TextAreas e Selects */
        .stTextInput input, .stTextArea textarea, div[data-baseweb="select"] > div { 
            background-color: #0b0c10 !important; 
            color: #ffffff !important; 
            border: 1px solid #45a29e !important; 
        }
        
        /* Texto interno dos Selects/Multiselects (tags, selected items) */
        div[data-baseweb="select"] span, div[data-baseweb="select"] div { 
            color: #ffffff !important; 
        }
        
        /* Botões */
        button { 
            background-color: #1f2833 !important; 
            color: #ffffff !important; 
            border: 1px solid #45a29e !important; 
        }
        button:hover { border-color: #ffffff !important; }
        </style>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <style>
        .stApp { background-color: #f4f6f9; color: #212529; }
        [data-testid="stSidebar"] { background-color: #ffffff; }
        [data-testid="stForm"] { background-color: #ffffff; border: 1px solid #dee2e6; }
        </style>
        """, unsafe_allow_html=True)

    col_title, col_theme = st.columns([0.9, 0.1])
    with col_title:
        st.title("🚀 Gerador de Especificações de Projeto Django")
    with col_theme:
        if st.button("🌓 Tema"):
            st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"
            st.rerun()

    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key:
        st.error("⚠️ OPENAI_API_KEY não encontrado no .env.")
        return

    # -------------------------
    # FORMULÁRIO DE PROJETO
    # -------------------------
    with st.form("project_form"):
        st.subheader("Detalhes do Projeto")

        project_name = st.text_input("Nome do Projeto")
        project_description = st.text_area("Descrição do Projeto")

        col1, col2 = st.columns(2)
        with col1:
            niche = st.selectbox(
                "Nicho / Segmento do Projeto",
                ["E-commerce", "SaaS", "Imobiliária", "Portal de Conteúdo", "Pet Shop","Confeitaria","Outros"]
            )
            functionalities = st.multiselect(
                "Funcionalidades Necessárias",
                ["Serviços", "Produtos", "agendamento"]
            )

        with col2:
            budget_range = st.selectbox(
                "Orçamento",
                ["R$ 1k-R$ 2k", "R$ 2k-R$ 5k", "R$ 5k-R$ 10k", "R$ 10k+"]
            )
            timeline = st.selectbox(
                "Prazo Desejado",
                ["1-3 meses", "3-6 meses", "6-12 meses"]
            )

        extra_notes = st.text_area("Contexto Adicional e Regras de Negócio (Opcional)")

        submitted = st.form_submit_button("Analyze Project")

        if submitted and project_name and project_description:
            try:
                with st.spinner("🔍 Analisando projeto usando tools PRO..."):
                    # ==========================================================
                    # 1️⃣ Montar input base
                    # ==========================================================
                    project_input = {
                        "project_name": project_name,
                        "project_description": project_description,
                        "niche": niche,
                        "functionalities": functionalities,
                        "budget_range": budget_range,
                        "timeline": timeline,
                        # Campos obrigatórios dos tools PRO:
                        "business_stage": "idea",
                        "risk_tolerance": "medium",
                        "extra_notes": extra_notes,
                    }

                    # ==========================================================
                    # 2️⃣ Tokens de entrada
                    # ==========================================================
                    input_tokens = count_tokens(MODEL_NAME, str(project_input))

                    # ==========================================================
                    # 3️⃣ EXECUTAR ANALYZE_PROJECT (CEO TOOL)
                    # ==========================================================
                    analyzer = AnalyzeProjectRequirements(**project_input)
                    analysis_markdown = analyzer.run()

                    # Pega o state gerado pelo tool
                    analysis_json = analyzer.context.get("project_analysis")

                    # ==========================================================
                    # 4️⃣ EXECUTAR CREATE_SPECIFICATION (CTO TOOL)
                    # ==========================================================
                    spec_tool = CreateTechnicalSpecification(
                        architecture_type="monolithic",
                        core_technologies="Python, Django, Bootstrap 5, PostgreSQL",
                        scalability_requirements="medium",
                        data_sensitivity="medium",
                        hosting_strategy="single_cloud",
                    )
                    # INJECT SHARED STATE (Copy data)
                    spec_tool.context.set("project_analysis", analyzer.context.get("project_analysis"))
                    
                    spec_markdown = spec_tool.run()
                    spec_json = spec_tool.context.get("technical_specification")

                    # ==========================================================
                    # 5️⃣ Tokens de saída
                    # ==========================================================
                    output_tokens = count_tokens(
                        MODEL_NAME,
                        analysis_markdown + spec_markdown
                    )

                    # ==========================================================
                    # 6️⃣ Registrar uso
                    # ==========================================================
                    log_data = {
                        "model": MODEL_NAME,
                        "input_tokens": input_tokens,
                        "output_tokens": output_tokens,
                        "project_name": project_name,
                    }
                    log_token_usage(log_data)

                    client.create_run(
                        name=f"Project Analysis - {project_name}",
                        run_type="chain",
                        inputs=project_input,
                        outputs={
                            "analysis_markdown": analysis_markdown,
                            "spec_markdown": spec_markdown,
                        },
                        metadata={"token_usage": log_data},
                    )

                    # ==========================================================
                    # 7️⃣ Exibição dos resultados
                    # ==========================================================
                    st.success("🎉 Análise concluída com sucesso!")

                    tabs = st.tabs([
                        "📘 Project Analysis (Markdown)",
                        "📙 Technical Specification (Markdown)",
                        "📊 Token Metrics",
                        "🧩 JSON Data (Interno)"
                    ])

                    with tabs[0]:
                        st.markdown(analysis_markdown)

                    with tabs[1]:
                        st.markdown(spec_markdown)

                    with tabs[2]:
                        st.metric("Input Tokens", input_tokens)
                        st.metric("Output Tokens", output_tokens)
                        st.write(compare_token_usage())

                    with tabs[3]:
                        st.json({
                            "analysis_json": analysis_json,
                            "spec_json": spec_json
                        })

            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

    # =============================
    # SIDEBAR
    # =============================
    with st.sidebar:
        st.subheader("Options")
        if st.button("Clear History"):
            st.session_state.messages = []
            st.rerun()


if __name__ == "__main__":
    main()