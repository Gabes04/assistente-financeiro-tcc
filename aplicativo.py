import streamlit as interface

from financeiro import ler_planilha, resumir_dados, perguntar_ia


interface.set_page_config(
    page_title="Assistente financeiro",
    page_icon="💬",
    layout="centered",
)

interface.title("Assistente financeiro")
interface.write(
    "Consulte receitas, despesas e saldo de uma planilha."
)
interface.caption(
    "Protótipo acadêmico com dados fictícios."
)

arquivo = interface.file_uploader(
    "Envie uma planilha CSV ou Excel",
    type=["csv", "xlsx"],
)

if arquivo is None:
    coluna_receitas, coluna_despesas, coluna_saldo = (
        interface.columns(3)
    )

    coluna_receitas.metric("Receitas", "R$ 0,00")
    coluna_despesas.metric("Despesas", "R$ 0,00")
    coluna_saldo.metric("Saldo", "R$ 0,00")

    interface.info(
        "Envie uma planilha CSV ou Excel para iniciar a análise."
    )
    interface.caption(
        "Nenhuma planilha carregada. "
        "Os zeros não representam uma análise financeira."
    )

    interface.stop()

try:
    if arquivo.size > 2 * 1024 * 1024:
        raise ValueError("O arquivo deve ter até 2 MB.")

    dados = ler_planilha(arquivo, arquivo.name)
    interface.caption(f"Arquivo selecionado: {arquivo.name}")

    periodos = ["Todos"] + sorted(
        dados["mes"].unique().tolist()
    )

    periodo = interface.selectbox(
        "Selecione o período",
        options=periodos,
    )

    resumo = resumir_dados(dados, periodo)

except ValueError as erro:
    interface.error(str(erro))
    interface.stop()

except Exception:
    interface.error(
        "Não foi possível abrir a planilha. "
        "Confira o formato, as colunas e a existência do arquivo."
    )
    interface.stop()


coluna_receitas, coluna_despesas, coluna_saldo = (
    interface.columns(3)
)

coluna_receitas.metric("Receitas", resumo["receitas"])
coluna_despesas.metric("Despesas", resumo["despesas"])
coluna_saldo.metric("Saldo", resumo["saldo"])

interface.caption(
    "Saldo = receitas − despesas dos lançamentos. "
    "Não inclui saldo inicial e não representa lucro contábil."
)

interface.subheader("Totais por categoria")

interface.dataframe(
    resumo["totais_por_categoria"],
    hide_index=True,
    use_container_width=True,
)

with interface.expander("Conferir lançamentos do período"):
    if periodo == "Todos":
        dados_exibidos = dados
    else:
        dados_exibidos = dados[dados["mes"] == periodo]

    interface.dataframe(
        dados_exibidos[
            ["data", "tipo", "categoria", "valor"]
        ],
        hide_index=True,
        use_container_width=True,
    )

interface.caption(
    f"Lançamentos no período: "
    f"{resumo['quantidade_lancamentos']}"
)

interface.divider()
interface.subheader("Converse com o assistente")

interface.write(
    "Faça perguntas sobre os dados do período selecionado."
)

interface.caption(
    "Exemplos: Qual foi o saldo? "
    "Qual categoria teve mais despesas? "
    "Explique as receitas e despesas do período."
)

with interface.expander("Configurar acesso à IA"):
    chave = interface.text_input(
        "Chave da API do Google AI Studio",
        type="password",
    )

    interface.markdown(
        "[Abrir Google AI Studio]"
        "(https://aistudio.google.com/api-keys)"
    )

    interface.caption(
        "Utilize um projeto na faixa gratuita. "
        "O serviço possui limites de uso."
    )

interface.caption(
    "Cada pergunta é independente, sem memória de conversa. "
    "Para consultar outro mês, altere o filtro acima."
)

with interface.form("formulario_pergunta"):
    pergunta = interface.text_area(
        "Sua pergunta",
        max_chars=1000,
        placeholder="Exemplo: Qual foi o saldo do período?",
    )

    autorizar_envio = interface.checkbox(
        "Enviar minha pergunta e o resumo financeiro ao Google."
    )

    enviar = interface.form_submit_button(
        "Perguntar ao assistente"
    )

if enviar:
    if not autorizar_envio:
        interface.warning(
            "Marque a opção de envio para consultar a IA."
        )

    elif not chave.strip():
        interface.warning(
            "Informe sua chave em Configurar acesso à IA."
        )

    elif not pergunta.strip():
        interface.warning("Digite uma pergunta.")

    else:
        try:
            with interface.spinner("Preparando a resposta..."):
                resposta = perguntar_ia(
                    pergunta,
                    resumo,
                    chave,
                )

            interface.markdown("**Resposta do assistente**")
            interface.markdown(resposta)

            interface.caption(
                "Resposta gerada por IA. "
                "Confira os valores nos indicadores e nas tabelas."
            )

        except ValueError as erro:
            interface.error(str(erro))