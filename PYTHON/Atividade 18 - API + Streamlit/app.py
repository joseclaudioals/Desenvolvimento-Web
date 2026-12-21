import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Quiz Web",
    page_icon="📝",
    layout="centered"
)


if "respostas" not in st.session_state:
    st.session_state.respostas = {}
if "enviado" not in st.session_state:
    st.session_state.enviado = False
if "resultado" not in st.session_state:
    st.session_state.resultado = None



@st.cache_data
def carregar_quiz():
    try:
        response = requests.get(f"{API_URL}/quiz")
        if response.status_code == 200:
            return response.json()
        st.error("Erro ao carregar o quiz do servidor.")
        return None
    except requests.exceptions.ConnectionError:
        st.error("Não foi possível conectar ao backend (FastAPI). Certifique-se de que ele está rodando.")
        return None


quiz = carregar_quiz()

if quiz:
    st.title(f"{quiz['titulo']}")
    st.caption(quiz["descricao"])
    st.divider()

    # Se ainda não submeteu o formulário, exibe as perguntas
    if not st.session_state.enviado:
        with st.form("form_quiz"):
            for q in quiz["questoes"]:
                st.subheader(f"Questão {q['id']}: {q['pergunta']}")

                opcoes_formatadas = [f"{chave}) {valor}" for chave, valor in q["opcoes"].items()]

                escolha = st.radio(
                    label="Escolha a alternativa correta:",
                    options=opcoes_formatadas,
                    key=f"q_{q['id']}",
                    index=None
                )

                # Armazenar a letra da opção escolhida (A, B, C ou D)
                if escolha:
                    letra_escolhida = escolha.split(")")[0]
                    st.session_state.respostas[q["id"]] = letra_escolhida

                st.divider()

            btn_submeter = st.form_submit_button("Enviar Respostas", use_container_width=True)

            if btn_submeter:
                if len(st.session_state.respostas) < len(quiz["questoes"]):
                    st.warning("Por favor, responda a todas as questões antes de enviar.")
                else:
                    payload = {"respostas": st.session_state.respostas}
                    res = requests.post(f"{API_URL}/quiz/validar", json=payload)

                    if res.status_code == 200:
                        st.session_state.resultado = res.json()
                        st.session_state.enviado = True
                        st.rerun()
                    else:
                        st.error("Erro ao processar as respostas na API.")

    else:
        resultado = st.session_state.resultado
        pontuacao = resultado["pontuacao"]
        total = resultado["total_questoes"]
        porcentagem = resultado["porcentagem"]

        st.header("Resultado Final")
        st.metric(
            label="Sua Pontuação",
            value=f"{pontuacao} / {total}",
            delta=f"{porcentagem}% de aproveitamento"
        )

        if porcentagem >= 70:
            st.success("Parabéns! Você demonstrou um ótimo conhecimento!")
        else:
            st.info("Bom esforço! Revise o conteúdo para fixar os conceitos.")

        st.subheader("Gabarito Detalhado:")

        for det in resultado["detalhes"]:
            if det["acertou"]:
                st.success(f"**Questão {det['id']}:** {det['pergunta']}\n\n"
                           f"**Sua resposta:** {det['resposta_aluno']} (Correta!)")
            else:
                st.error(f"**Questão {det['id']}:** {det['pergunta']}\n\n"
                         f"**Sua resposta:** {det['resposta_aluno']} | **Resposta Correta:** {det['resposta_correta']}")

            st.caption(f"**Explicação:** {det['explicacao']}")
            st.markdown("---")

        if st.button("Tentar Novamente"):
            st.session_state.respostas = {}
            st.session_state.enviado = False
            st.session_state.resultado = None
            st.rerun()