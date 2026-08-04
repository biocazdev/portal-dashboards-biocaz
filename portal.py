# ============================================================
# PORTAL DE DASHBOARDS — STREAMLIT
# ============================================================
# Centraliza os dashboards da empresa segmentados por setor,
# com controle de acesso por área (RH, Compras, Fiscal, etc.).

import base64
from datetime import datetime, timedelta
from pathlib import Path

import streamlit as st

import acessos
from auth import (
    _esta_na_nuvem,
    alterar_perfil_administrador,
    alterar_propria_senha,
    alterar_status_usuario,
    atualizar_areas_usuario,
    autenticar_usuario,
    cadastrar_usuario,
    inicializar_banco,
    listar_usuarios,
    obter_areas_usuario,
    redefinir_senha,
)
from areas_dashboards import (
    AREAS,
    CARDS_POR_LINHA,
    COR_FUNDO,
    COR_PRETO,
    COR_PRIMARIA,
    COR_SECUNDARIA,
    DASHBOARDS,
    dashboards_visiveis,
    url_do_dashboard,
)

NOME_PORTAL = "Portal de Dashboards"
LOGO_PATH = Path(__file__).resolve().parent / "logo.png"
# Versão em alta resolução (usada quando disponível para evitar perda de qualidade)
LOGO_HR_PATH = Path(__file__).resolve().parent / "logo_hr.png"


def _formatar_data_hora(texto: str) -> str:
    """Normaliza data_hora para o padrão dd-mm-aaaa hh:mm:ss, aceitando
    registros antigos no formato aaaa-mm-dd hh:mm:ss."""
    for fmt in acessos.FORMATOS_DATA_HORA:
        try:
            return datetime.strptime(texto, fmt).strftime(acessos.FORMATO_DATA_HORA)
        except ValueError:
            continue
    return texto


def _logo_caminho() -> Path:
    """Retorna o caminho da logo em alta resolução (ou a original)."""
    return LOGO_HR_PATH if LOGO_HR_PATH.is_file() else LOGO_PATH


def _logo_html(largura: int = 320) -> str:
    """Retorna a logo centralizada em HTML (mantém a resolução)."""
    caminho = _logo_caminho()
    if not caminho.is_file():
        return ""
    dados = base64.b64encode(caminho.read_bytes()).decode("utf-8")
    return (
        f'<div style="text-align:center; margin: 12px 0 4px 0;">'
        f'<img src="data:image/png;base64,{dados}" width="{largura}px" '
        f'style="max-width:100%; height:auto;"/></div>'
    )


# ============================================================
# CONFIGURAÇÃO INICIAL
# ============================================================

st.set_page_config(
    page_title=NOME_PORTAL,
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


def _garantir_admin_padrao() -> None:
    """Cria um administrador padrão caso não exista nenhum."""
    if any(u["administrador"] for u in listar_usuarios()):
        return
    try:
        admin_user = st.secrets.get("ADMIN_USER", "admin")
        admin_pass = st.secrets.get("ADMIN_PASSWORD", "admin123")
    except Exception:
        admin_user, admin_pass = "admin", "admin123"
    try:
        cadastrar_usuario(
            nome="Administrador",
            usuario=admin_user,
            senha=admin_pass,
            administrador=True,
        )
    except ValueError:
        pass


inicializar_banco()
_garantir_admin_padrao()


# ============================================================
# ESTILO (CORES DA MARCA)
# ============================================================

def aplicar_estilo() -> None:
    st.markdown(
        f"""
        <style>
            :root {{
                --portal-verde: {COR_PRIMARIA};
                --portal-azul: {COR_SECUNDARIA};
                --portal-preto: {COR_PRETO};
            }}

            .stApp {{
                background-color: {COR_FUNDO};
            }}

            [data-testid="stSidebar"] {{
                background-color: {COR_FUNDO};
            }}

            .portal-hero {{
                background: linear-gradient(
                    135deg, {COR_SECUNDARIA} 0%, {COR_PRIMARIA} 100%
                );
                color: #FFFFFF;
                border-radius: 18px;
                padding: 28px 32px;
                margin-bottom: 24px;
            }}

            .portal-hero h1 {{
                margin: 0 0 4px 0;
                font-size: 30px;
                font-weight: 800;
            }}

            .portal-hero p {{
                margin: 0;
                font-size: 15px;
                opacity: 0.92;
            }}

            .portal-saudacao {{
                color: {COR_SECUNDARIA};
                font-size: 15px;
                margin-bottom: 16px;
            }}

            .area-titulo {{
                color: {COR_PRETO};
                font-size: 20px;
                font-weight: 700;
                margin: 8px 0 12px 0;
            }}

            .card {{
                background-color: {COR_FUNDO};
                border: 1px solid #E5E9F2;
                border-top: 5px solid {COR_PRIMARIA};
                border-radius: 14px;
                padding: 18px 18px 14px 18px;
                margin-bottom: 14px;
                box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
                height: 100%;
            }}

            .card-icone {{
                font-size: 30px;
                margin-bottom: 6px;
            }}

            .card-titulo {{
                color: {COR_PRETO};
                font-size: 16px;
                font-weight: 700;
                line-height: 1.25;
            }}

            .card-badge {{
                display: inline-block;
                margin: 6px 0;
                padding: 2px 10px;
                border-radius: 999px;
                font-size: 11px;
                font-weight: 600;
            }}

            .card-descricao {{
                color: #555F73;
                font-size: 13px;
                line-height: 1.45;
                margin-top: 4px;
            }}

            .card-em-breve {{
                color: #9AA3B2;
                font-size: 12px;
                font-weight: 600;
                margin-top: 8px;
            }}

            /* Bloco do formulário de login */
            .bloco-login {{
                max-width: 560px;
                margin: 40px auto 0 auto;
                padding: 30px;
                background-color: {COR_FUNDO};
                border: 1px solid #E5E9F2;
                border-top: 5px solid {COR_PRIMARIA};
                border-radius: 16px;
                box-shadow: 0 4px 14px rgba(0, 0, 0, 0.08);
            }}

            .titulo-login {{
                text-align: center;
                color: {COR_SECUNDARIA};
                font-size: 30px;
                font-weight: 800;
                margin-top: 12px;
                margin-bottom: 4px;
            }}

            .subtitulo-login {{
                text-align: center;
                color: #6B7280;
                font-size: 15px;
                margin-bottom: 24px;
            }}

            /* Formulário de login: quadro um pouco menor que o do título */
            [data-testid="stForm"] {{
                max-width: 500px;
                margin: 24px auto 0 auto;
                padding: 26px 28px;
                background-color: {COR_FUNDO};
                border: 1px solid #E5E9F2;
                border-top: 5px solid {COR_SECUNDARIA};
                border-radius: 16px;
                box-shadow: 0 4px 14px rgba(0, 0, 0, 0.08);
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# LOGIN
# ============================================================

def exibir_login() -> None:
    """Exibe a tela de acesso ao portal."""

    aplicar_estilo()

    st.markdown(_logo_html(320), unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="bloco-login">
            <div class="titulo-login">📊 {NOME_PORTAL}</div>
            <div class="subtitulo-login">
                Centralize os dashboards da empresa e acesse pelos setores.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("login_portal"):
        usuario = st.text_input("Usuário", placeholder="seu.usuario")
        senha = st.text_input("Senha", type="password")
        entrar = st.form_submit_button("Entrar", width="stretch")

    if entrar:
        dados = autenticar_usuario(usuario, senha)
        if dados:
            acessos.registrar_acesso_imediato(
                usuario=dados["usuario"],
                nome=dados["nome"],
                tipo="login",
                detalhe="Entrou no portal",
            )
            st.session_state["autenticado"] = True
            st.session_state["usuario_id"] = dados["id"]
            st.session_state["usuario"] = dados["usuario"]
            st.session_state["nome_usuario"] = dados["nome"]
            st.session_state["administrador"] = dados["administrador"]
            st.session_state["trocar_senha_pendente"] = bool(
                dados.get("trocar_senha", False)
            )
            st.rerun()
        else:
            acessos.registrar_acesso_imediato(
                usuario=usuario,
                nome="",
                tipo="login_falho",
                detalhe="Falha de login",
            )
            st.error("Usuário ou senha inválidos.")


def verificar_login() -> None:
    """Interrompe a aplicação caso não haja usuário autenticado."""
    if not st.session_state.get("autenticado", False):
        exibir_login()
        st.stop()


def sair() -> None:
    # Garante que os acessos pendentes sejam enviados antes de encerrar a sessão.
    acessos.sincronizar_acessos()
    st.session_state.clear()
    st.rerun()


def exibir_troca_senha_obrigatoria() -> None:
    """Força o usuário a trocar a senha provisória antes de usar o portal."""
    usuario_id = st.session_state.get("usuario_id")
    nome_usuario = st.session_state.get("nome_usuario", "Usuário")

    aplicar_estilo()

    st.markdown(_logo_html(220), unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="bloco-login">
            <div class="titulo-login">🔑 Altere sua senha</div>
            <div class="subtitulo-login">
                Olá, <b>{nome_usuario}</b>! Você entrou com uma senha
                provisória. Defina uma nova senha para continuar.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("form_troca_senha_obrigatoria"):
        nova_senha = st.text_input("Nova senha", type="password")
        confirmar_senha = st.text_input(
            "Confirme a nova senha", type="password"
        )
        trocar = st.form_submit_button(
            "Salvar nova senha", width="stretch"
        )

    if trocar:
        if nova_senha != confirmar_senha:
            st.error(
                "As senhas não coincidem. Verifique se digitou igual, "
                "sem espaços extras."
            )
        else:
            try:
                alterar_propria_senha(usuario_id, nova_senha)
                st.session_state["trocar_senha_pendente"] = False
                st.success("Senha alterada com sucesso! Já pode usar o portal.")
                st.rerun()
            except ValueError as erro:
                st.error(str(erro))

    if st.button("🚪 Sair", width="stretch"):
        sair()


# ============================================================
# BLOCO: CABEÇALHO DO PORTAL
# ============================================================

def _hero(quantidade_dashboards: int) -> None:
    st.markdown(
        f"""
        <div class="portal-hero">
            <h1>📊 {NOME_PORTAL}</h1>
            <p>
                {quantidade_dashboards} dashboard(s) disponíveis para você,
                organizados por setor.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _logar_acesso_dashboard(dashboard: dict) -> None:
    """Callback dos botões de dashboard: registra a abertura."""
    acessos.registrar_acesso_imediato(
        usuario=st.session_state.get("usuario", ""),
        nome=st.session_state.get("nome_usuario", ""),
        tipo="dashboard",
        detalhe=dashboard["nome"],
        area=dashboard["area"],
    )


def _cartao(dashboard: dict, cor_area: str) -> None:
    """Renderiza o card de um dashboard dentro de uma coluna."""
    area = AREAS.get(dashboard["area"], {})
    nome_area = area.get("nome", dashboard["area"])
    url = url_do_dashboard(dashboard)

    st.markdown(
        f"""
        <div class="card" style="border-top-color: {cor_area};">
            <div class="card-icone">{dashboard["icone"]}</div>
            <div class="card-titulo">{dashboard["nome"]}</div>
            <div class="card-badge"
                 style="background: {cor_area}1A; color: {cor_area};">
                {nome_area}
            </div>
            <div class="card-descricao">{dashboard["descricao"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if url:
        st.link_button(
            "Abrir dashboard",
            url,
            width="stretch",
            type="primary",
            on_click=_logar_acesso_dashboard,
            args=(dashboard,),
        )
    else:
        st.markdown(
            '<div class="card-em-breve">⏳ Em breve</div>',
            unsafe_allow_html=True,
        )


def _exibir_visao_geral() -> None:
    """Página principal com os dashboards liberados por setor."""

    areas_usuario = _areas_acesso_usuario()
    visiveis = dashboards_visiveis(areas_usuario)
    total_dashboards = sum(len(d) for d in visiveis.values())

    _hero(total_dashboards)

    if total_dashboards == 0:
        st.warning(
            "Você ainda não possui acesso a nenhum setor. "
            "Solicite ao administrador a liberação das suas áreas."
        )
        return

    for slug_area, dashboards in visiveis.items():
        if not dashboards:
            continue
        area = AREAS[slug_area]
        st.markdown(
            f'<div class="area-titulo">{area["icone"]} {area["nome"]}</div>',
            unsafe_allow_html=True,
        )

        linhas = [
            dashboards[i:i + CARDS_POR_LINHA]
            for i in range(0, len(dashboards), CARDS_POR_LINHA)
        ]

        for linha in linhas:
            colunas = st.columns(len(linha))
            for coluna, dash in zip(colunas, linha):
                with coluna:
                    _cartao(dash, area["cor"])


def _areas_do_usuario_logado() -> list[str]:
    """Retorna as áreas liberadas para o usuário da sessão."""
    usuarios = listar_usuarios()
    usuario_id = st.session_state.get("usuario_id")
    for u in usuarios:
        if u["id"] == usuario_id:
            return obter_areas_usuario(u)
    return []


def _areas_acesso_usuario() -> list[str]:
    """Áreas liberadas para o usuário atual (administrador: todas)."""
    if st.session_state.get("administrador", False):
        return list(AREAS)
    return _areas_do_usuario_logado()


def _exibir_area(slug_area: str) -> None:
    """Página de um setor, exibindo os dashboards liberados."""
    area = AREAS[slug_area]
    dashboards = [d for d in DASHBOARDS if d["area"] == slug_area]

    st.markdown(
        f"""
        <div class="portal-hero">
            <h1>{area["icone"]} {area["nome"]}</h1>
            <p>Dashboards disponíveis para este setor.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not dashboards:
        st.info("Nenhum dashboard cadastrado para este setor ainda.")
        return

    linhas = [
        dashboards[i:i + CARDS_POR_LINHA]
        for i in range(0, len(dashboards), CARDS_POR_LINHA)
    ]
    for linha in linhas:
        colunas = st.columns(len(linha))
        for coluna, dash in zip(colunas, linha):
            with coluna:
                _cartao(dash, area["cor"])


# ============================================================
# BLOCO: ADMINISTRAÇÃO
# ============================================================

def exibir_administracao() -> None:
    """Painel do administrador para gerenciar usuários e acessos."""

    st.title("⚙️ Administração do Portal")
    st.caption("Cadastre usuários, libere/bloqueie acessos e defina os setores de cada um.")

    aba_cadastro, aba_acessos, aba_senha, aba_rastreabilidade = st.tabs(
        [
            "Cadastrar usuário",
            "Acessos e setores",
            "Redefinir senha",
            "📋 Rastreabilidade",
        ]
    )

    usuarios = listar_usuarios()
    opcoes = {
        f"{item['nome']} — {item['usuario']}": item
        for item in usuarios
    }

    with aba_cadastro:
        st.subheader("Cadastrar novo usuário")

        with st.form("formulario_novo_usuario"):
            nome = st.text_input("Nome completo")
            usuario = st.text_input("Usuário de acesso")
            senha = st.text_input("Senha inicial", type="password")
            administrador = st.checkbox("Este usuário será administrador")
            senha_provisoria = st.checkbox(
                "Senha provisória — usuário trocará no primeiro acesso"
            )
            cadastrar = st.form_submit_button(
                "Cadastrar usuário", width="stretch"
            )

        if cadastrar:
            try:
                cadastrar_usuario(
                    nome=nome,
                    usuario=usuario,
                    senha=senha,
                    administrador=administrador,
                    trocar_senha=senha_provisoria,
                )
                st.success("Usuário cadastrado com sucesso.")
                st.rerun()
            except ValueError as erro:
                st.error(str(erro))

    with aba_acessos:
        st.subheader("Controle de acesso por setor")

        if not usuarios:
            st.info("Nenhum usuário cadastrado.")
        else:
            usuario_selecionado = st.selectbox(
                "Selecione o usuário",
                options=list(opcoes),
                key="usuario_controle_acesso",
            )
            dados_usuario = opcoes[usuario_selecionado]

            status_atual = "Liberado" if dados_usuario["ativo"] else "Bloqueado"
            perfil_atual = (
                "Administrador" if dados_usuario["administrador"] else "Usuário comum"
            )
            st.write(f"**Status:** {status_atual}  •  **Perfil:** {perfil_atual}")

            coluna_1, coluna_2 = st.columns(2)

            with coluna_1:
                if dados_usuario["ativo"]:
                    if st.button("🔒 Bloquear acesso", width="stretch"):
                        alterar_status_usuario(
                            usuario_id=dados_usuario["id"], ativo=False
                        )
                        st.success("Acesso bloqueado.")
                        st.rerun()
                else:
                    if st.button("✅ Liberar acesso", width="stretch"):
                        alterar_status_usuario(
                            usuario_id=dados_usuario["id"], ativo=True
                        )
                        st.success("Acesso liberado.")
                        st.rerun()

            with coluna_2:
                novo_perfil = not bool(dados_usuario["administrador"])
                texto_botao = (
                    "Tornar usuário comum"
                    if dados_usuario["administrador"]
                    else "Tornar administrador"
                )
                if st.button(texto_botao, width="stretch"):
                    alterar_perfil_administrador(
                        usuario_id=dados_usuario["id"],
                        administrador=novo_perfil,
                    )
                    st.success("Perfil atualizado.")
                    st.rerun()

            st.divider()

            st.markdown("**Setores liberados para este usuário:**")
            if dados_usuario["administrador"]:
                st.caption("Administradores visualizam todos os setores do portal.")
            else:
                labels = {
                    slug: f'{area["icone"]} {area["nome"]}'
                    for slug, area in AREAS.items()
                }
                areas_atual = obter_areas_usuario(dados_usuario)
                novas_areas = st.multiselect(
                    "Áreas de acesso",
                    options=list(labels),
                    default=areas_atual,
                    format_func=lambda slug: labels[slug],
                    key=f"areas_{dados_usuario['id']}",
                )
                if st.button("Salvar setores", width="stretch"):
                    atualizar_areas_usuario(dados_usuario["id"], novas_areas)
                    st.success("Setores atualizados com sucesso.")
                    st.rerun()

        st.divider()
        st.subheader("Usuários cadastrados")

        tabela_usuarios = [
            {
                "Nome": item["nome"],
                "Usuário": item["usuario"],
                "Perfil": (
                    "Administrador" if item["administrador"] else "Usuário"
                ),
                "Acesso": "Liberado" if item["ativo"] else "Bloqueado",
                "Trocar senha": (
                    "Pendente" if item.get("trocar_senha") else "—"
                ),
                "Setores": (
                    "Todos"
                    if item["administrador"]
                    else ", ".join(
                        AREAS.get(a, {}).get("nome", a)
                        for a in obter_areas_usuario(item)
                    ) or "—"
                ),
                "Criado em": item["criado_em"],
            }
            for item in usuarios
        ]
        st.dataframe(
            tabela_usuarios,
            width="stretch",
            hide_index=True,
        )

    with aba_senha:
        st.subheader("Redefinir senha")

        if not usuarios:
            st.info("Nenhum usuário cadastrado.")
        else:
            usuario_senha = st.selectbox(
                "Selecione o usuário",
                options=list(opcoes),
                key="usuario_redefinir_senha",
            )
            dados_usuario_senha = opcoes[usuario_senha]

            with st.form("form_redefinir_senha"):
                nova_senha = st.text_input(
                    "Nova senha", type="password"
                )
                confirmar_senha = st.text_input(
                    "Confirme a nova senha", type="password"
                )
                senha_provisoria = st.checkbox(
                    "Senha provisória — usuário trocará no próximo acesso",
                    key="redefinir_senha_provisoria",
                )
                redefinir = st.form_submit_button(
                    "Redefinir senha", width="stretch"
                )

            if redefinir:
                if nova_senha != confirmar_senha:
                    st.error(
                        "As senhas não coincidem "
                        f"(comprimentos: nova = {len(nova_senha)}, "
                        f"confirmação = {len(confirmar_senha)}). "
                        "Verifique se digitou igual, sem espaços extras."
                    )
                else:
                    try:
                        redefinir_senha(
                            usuario_id=dados_usuario_senha["id"],
                            nova_senha=nova_senha,
                            trocar_senha=senha_provisoria,
                        )
                        st.success("Senha redefinida com sucesso.")
                    except ValueError as erro:
                        st.error(str(erro))

    with aba_rastreabilidade:
        st.subheader("Quem acessou os dashboards")
        st.caption(
            "Registra logins, falhas de login e aberturas de dashboards pelo portal."
        )

        if _esta_na_nuvem():
            col_sinc, col_txt = st.columns([1, 3])
            with col_sinc:
                if st.button("🔄 Sincronizar acessos", width="stretch"):
                    if acessos.sincronizar_acessos():
                        st.success("Acessos sincronizados com o repositório.")
                        st.rerun()
                    else:
                        st.error("Falha ao sincronizar com o GitHub.")
            with col_txt:
                st.caption(
                    "Na nuvem os acessos são enviados ao repositório ao "
                    "clicar aqui."
                )

        registros = acessos.listar_acessos()

        if not registros:
            st.info("Nenhum acesso registrado ainda.")
        else:
            tipos = sorted({r["tipo"] for r in registros})
            usuarios = sorted({r["usuario"] for r in registros})

            col_tipo, col_usuario = st.columns(2)
            with col_tipo:
                tipo_sel = st.selectbox(
                    "Tipo", ["Todos"] + tipos, key="rastreabilidade_tipo"
                )
            with col_usuario:
                usuario_sel = st.selectbox(
                    "Usuário", ["Todos"] + usuarios, key="rastreabilidade_usuario"
                )

            filtrar_periodo = st.checkbox(
                "Filtrar por período", key="rastreabilidade_periodo"
            )
            if filtrar_periodo:
                hoje = datetime.now().date()
                col_ini, col_fim = st.columns(2)
                with col_ini:
                    data_ini = st.date_input(
                        "De", hoje - timedelta(days=7), key="rastreabilidade_ini"
                    )
                with col_fim:
                    data_fim = st.date_input("Até", hoje, key="rastreabilidade_fim")
            else:
                data_ini, data_fim = None, None

            filtrados = registros
            if tipo_sel != "Todos":
                filtrados = [r for r in filtrados if r["tipo"] == tipo_sel]
            if usuario_sel != "Todos":
                filtrados = [r for r in filtrados if r["usuario"] == usuario_sel]
            if data_ini and data_fim:
                def _no_periodo(r: dict) -> bool:
                    dia = acessos._chave_ordenacao(r).date()
                    return data_ini <= dia <= data_fim

                filtrados = [r for r in filtrados if _no_periodo(r)]

            st.metric("Registros exibidos", len(filtrados))

            tabela_acessos = [
                {
                    "Data e hora": _formatar_data_hora(r["data_hora"]),
                    "Usuário": r["usuario"],
                    "Nome": r["nome"],
                    "Tipo": acessos.TIPO_ROTULO.get(r["tipo"], r["tipo"]),
                    "Detalhe": r["detalhe"],
                    "Setor": (
                        AREAS.get(r["area"], {}).get("nome", r["area"])
                        if r.get("area")
                        else ""
                    ),
                }
                for r in filtrados
            ]
            st.dataframe(tabela_acessos, width="stretch", hide_index=True)

            st.download_button(
                "⬇️ Baixar CSV",
                data=acessos.acessos_para_csv(filtrados),
                file_name="acessos.csv",
                mime="text/csv",
                width="stretch",
            )


# ============================================================
# APLICAÇÃO
# ============================================================

verificar_login()

aplicar_estilo()

if st.session_state.get("trocar_senha_pendente", False):
    exibir_troca_senha_obrigatoria()
    st.stop()

def _montar_opcoes_navegacao() -> dict[str, str]:
    """Retorna um dicionário {rótulo do menu: chave de navegação}."""
    opcoes = {"🏠 Visão geral": "inicio"}
    for slug in _areas_acesso_usuario():
        area = AREAS[slug]
        opcoes[f'{area["icone"]} {area["nome"]}'] = slug
    if st.session_state.get("administrador", False):
        opcoes["⚙️ Administração"] = "admin"
    return opcoes


def _dashboards_da_area(slug_area: str) -> list[dict]:
    """Retorna os dashboards cadastrados em um setor."""
    return [d for d in DASHBOARDS if d["area"] == slug_area]


with st.sidebar:
    if LOGO_PATH.is_file():
        st.image(str(_logo_caminho()), width=220)

    nome_usuario = st.session_state.get("nome_usuario", "Usuário")
    st.markdown(
        f'<div class="portal-saudacao">👋 Olá, <b>{nome_usuario}</b></div>',
        unsafe_allow_html=True,
    )

    opcoes = _montar_opcoes_navegacao()
    pagina = st.radio(
        "Navegação",
        list(opcoes),
        label_visibility="collapsed",
        key="pagina_navegacao",
    )
    chave_pagina = opcoes[pagina]

    # Submenus: dashboards do setor selecionado.
    if chave_pagina in AREAS:
        dashboards_area = _dashboards_da_area(chave_pagina)
        st.markdown("**Dashboards**")
        for dash in dashboards_area:
            url = url_do_dashboard(dash)
            if url:
                st.link_button(
                    f'{dash["icone"]} {dash["nome"]}',
                    url,
                    width="stretch",
                    on_click=_logar_acesso_dashboard,
                    args=(dash,),
                )
            else:
                st.markdown(
                    f'<div class="card-em-breve">'
                    f'{dash["icone"]} {dash["nome"]} · Em breve</div>',
                    unsafe_allow_html=True,
                )

    st.divider()

    agora = datetime.now()
    st.caption(f"Atualizado em {agora.strftime('%d/%m/%Y %H:%M')}")

    if st.button("🚪 Sair", width="stretch"):
        sair()

if chave_pagina == "inicio":
    _exibir_visao_geral()
elif chave_pagina == "admin":
    exibir_administracao()
else:
    _exibir_area(chave_pagina)
