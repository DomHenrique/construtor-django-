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
        st.error("⚠️ Chave de API não configurada. Contate o administrador.")
        return

    # -------------------------
    # RATE LIMITING POR SESSÃO
    # -------------------------
    if "request_count" not in st.session_state:
        st.session_state.request_count = 0

    if st.session_state.request_count >= 10:
        st.warning("⚠️ Limite de análises por sessão atingido (10). Reinicie a página para continuar.")
        return

    # -------------------------
    # FORMULÁRIO DE PROJETO
    # -------------------------
    with st.form("project_form"):
        st.subheader("Variáveis Comerciais e de Design")

        # 1. & 2. Nome e Nicho
        col_nome, col_nicho = st.columns(2)
        with col_nome:
            empresa_nome = st.text_input("Nome da Empresa", placeholder="Ex: Clínica Odontológica Silva")
        with col_nicho:
            nicho_mercado = st.text_input("Nicho de Mercado", placeholder="Ex: Clínica Odontológica")

        st.markdown("---")
        
        # 3. Cores da Marca
        st.write("**Cores da Marca**")
        col_c1, col_c2, col_c3, col_c4 = st.columns(4)
        with col_c1:
            cor_primary = st.color_picker("Primary", "#dc6f00")
        with col_c2:
            cor_primary_dark = st.color_picker("Primary Dark", "#a15200")
        with col_c3:
            cor_primary_light = st.color_picker("Primary Light", "#ff9d3d")
        with col_c4:
            cor_accent = st.color_picker("Accent", "#0055ff")

        st.markdown("---")

        # 4. Tipografia
        st.write("**Tipografia (Google Fonts)**")
        col_f1, col_f2 = st.columns(2)
        with col_f1:
            fonte_primaria = st.text_input("Fonte Primária", value="Inter")
        with col_f2:
            fonte_secundaria = st.text_input("Fonte Secundária", value="Roboto")

        st.markdown("---")

        # 5. Dados do Superusuário
        st.write("**Dados do Superusuário Admin**")
        col_u1, col_u2, col_u3 = st.columns(3)
        with col_u1:
            admin_username = st.text_input("Admin Username", value="admin")
        with col_u2:
            admin_email = st.text_input("Admin Email", value="admin@empresa.com")
        with col_u3:
            admin_password = st.text_input("Admin Password", type="password")

        st.markdown("---")

        # 6. Dados da Primeira Unidade (Matriz)
        st.write("**Dados da Primeira Unidade (Matriz)**")
        col_end1, col_end2, col_end3, col_end4 = st.columns([2, 1, 1, 1])
        with col_end1:
            endereco = st.text_input("Endereço Completo")
        with col_end2:
            cidade = st.text_input("Cidade")
        with col_end3:
            estado = st.text_input("Estado", max_chars=2)
        with col_end4:
            cep = st.text_input("CEP")
            
        col_cont1, col_cont2, col_cont3 = st.columns(3)
        with col_cont1:
            telefone = st.text_input("Telefone Fixo")
        with col_cont2:
            whatsapp = st.text_input("WhatsApp")
        with col_cont3:
            email_contato = st.text_input("E-mail de Contato")

        horario_funcionamento = st.text_area("Horário de Funcionamento", placeholder="Ex: Seg a Sex das 08h às 18h")
        link_google_maps_iframe = st.text_area("Link do Google Maps (Iframe SRC)")
        link_rota_google_maps = st.text_input("Link de Rota do Google Maps")

        submitted = st.form_submit_button("Gerar Especificação do Sistema")

        if submitted and empresa_nome and nicho_mercado:
            try:
                with st.spinner("🔍 Analisando dados para gerar Especificação..."):
                    # ==========================================================
                    # 1️⃣ Montar input base
                    # ==========================================================
                    project_input = {
                        "empresa_nome": empresa_nome,
                        "nicho_mercado": nicho_mercado,
                        "cor_primary": cor_primary,
                        "cor_primary_dark": cor_primary_dark,
                        "cor_primary_light": cor_primary_light,
                        "cor_accent": cor_accent,
                        "fonte_primaria": fonte_primaria,
                        "fonte_secundaria": fonte_secundaria,
                        "admin_username": admin_username,
                        "admin_email": admin_email,
                        "admin_password": admin_password,
                        "endereco": endereco,
                        "cidade": cidade,
                        "estado": estado,
                        "cep": cep,
                        "telefone": telefone,
                        "whatsapp": whatsapp,
                        "email_contato": email_contato,
                        "horario_funcionamento": horario_funcionamento,
                        "link_google_maps_iframe": link_google_maps_iframe,
                        "link_rota_google_maps": link_rota_google_maps,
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
                        "project_name": empresa_nome,
                    }
                    log_token_usage(log_data)

                    # LangSmith tracing — opcional, falha silenciosa
                    if client is not None:
                        try:
                            client.create_run(
                                name=f"Project Analysis - {empresa_nome}",
                                run_type="chain",
                                inputs=project_input,
                                outputs={
                                    "analysis_markdown": analysis_markdown,
                                    "spec_markdown": spec_markdown,
                                },
                                metadata={"token_usage": log_data},
                            )
                        except Exception as langsmith_err:
                            import logging
                            logging.getLogger(__name__).warning(
                                f"LangSmith tracing falhou (não crítico): {langsmith_err}"
                            )

                    # ==========================================================
                    # 7️⃣ Exibição dos resultados
                    # ==========================================================
                    st.session_state.request_count += 1
                    st.success("🎉 Análise concluída com sucesso!")

                    tabs = st.tabs([
                        "📘 Project Analysis (Markdown)",
                        "📙 Technical Specification (Markdown)",
                        "📝 Relatório Completo",
                        "📊 Token Metrics",
                        "🧩 JSON Data (Interno)"
                    ])

                    with tabs[0]:
                        st.markdown(analysis_markdown)

                    with tabs[1]:
                        st.markdown(spec_markdown)

                    with tabs[2]:
                        full_report = f"# {empresa_nome}\n\n{analysis_markdown}\n\n---\n\n{spec_markdown}"
                        st.download_button(
                            label="📥 Baixar Relatório (.md)",
                            data=full_report,
                            file_name=f"{empresa_nome.replace(' ', '_').lower()}_relatorio.md",
                            mime="text/markdown"
                        )
                        st.markdown(full_report)

                    with tabs[3]:
                        st.metric("Input Tokens", input_tokens)
                        st.metric("Output Tokens", output_tokens)
                        st.write(compare_token_usage())

                    with tabs[4]:
                        st.json({
                            "analysis_json": analysis_json,
                            "spec_json": spec_json
                        })

            except Exception as e:
                # Log o erro completo internamente (não exibir ao usuário por segurança)
                import logging
                logging.getLogger(__name__).error(f"Erro no processamento: {e}", exc_info=True)
                st.error("❌ Ocorreu um erro ao processar sua solicitação. Tente novamente mais tarde.")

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