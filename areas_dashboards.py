# ============================================================
# CONFIGURAÇÃO DO PORTAL — ÁREAS E DASHBOARDS
# ============================================================
# Este arquivo é o coração do portal. Para incluir um novo
# dashboard, basta adicionar um item na lista DASHBOARDS e,
# se o setor ainda não existir, criar a chave em AREAS.

# Cores oficiais da marca
COR_PRIMARIA = "#43AA8A"    # verde
COR_SECUNDARIA = "#0C1B7D"  # azul-marinho
COR_PRETO = "#000000"       # preto
COR_FUNDO = "#FFFFFF"       # fundo do portal

# Áreas (setores) do portal.
# "cor" alterna o destaque visual de cada setor.
AREAS = {
    "rh":            {"nome": "Recursos Humanos", "icone": "👥", "cor": COR_PRIMARIA},
    "compras":       {"nome": "Compras",          "icone": "🛒", "cor": COR_SECUNDARIA},
    "fiscal":        {"nome": "Fiscal",           "icone": "🧾", "cor": COR_PRIMARIA},
    "contabilidade": {"nome": "Contabilidade",    "icone": "📒", "cor": COR_SECUNDARIA},
    "financeiro":    {"nome": "Financeiro",       "icone": "💰", "cor": COR_PRIMARIA},
    "comercial":     {"nome": "Comercial",        "icone": "📈", "cor": COR_SECUNDARIA},
    "industrial":    {"nome": "Industrial",       "icone": "🏭", "cor": COR_PRIMARIA},
    "ti":            {"nome": "Tecnologia da Informação", "icone": "💻", "cor": COR_SECUNDARIA},
}

# Dashboards disponíveis no portal.
#   area       -> chave do dicionário AREAS acima
#   icone/nome/descricao -> texto exibido no card
#   arquivo    -> arquivo .py do dashboard (para subir via iniciar_portal.bat)
#   porta      -> porta local onde o dashboard é aberto (para teste local)
#   url        -> endereço público de acesso (Streamlit Cloud / Cloud Run)
#   url_local  -> endereço local (opcional; usado só quando rodando no notebook)
#   (deixe arquivo/porta/url vazios para exibir como "Em breve")
DASHBOARDS = [
    {
        "id": "gpe",
        "nome": "Gestão de Pessoas",
        "area": "rh",
        "descricao": "Folha de pagamento, proventos, descontos e indicadores de RH.",
        "icone": "👥",
        "arquivo": "GPE.py",
        "porta": 8501,
        "url": "https://dash-gpe.streamlit.app",
        "url_local": "http://localhost:8501",
    },
    {
        "id": "treinamentos",
        "nome": "Treinamentos e Desenvolvimento",
        "area": "rh",
        "descricao": "Acompanhamento de treinamentos, horas e certificações da equipe.",
        "icone": "🎓",
        "arquivo": "",
        "porta": None,
        "url": "",
    },
    {
        "id": "suprimentos",
        "nome": "Compras e Suprimentos",
        "area": "compras",
        "descricao": "Saving de negociação, custo evitado, PMP e valor total das compras.",
        "icone": "🛒",
        "arquivo": "COMPRAS/app.py",
        "porta": 8503,
        "url": "https://dashboard-suplly.streamlit.app",
        "url_local": "http://localhost:8503",
    },
    {
        "id": "frete_outbound",
        "nome": "Frete Outbound — % sobre Vendas",
        "area": "compras",
        "descricao": "Frete de saída (CT-e e autônomo) sobre o valor das vendas, por mês, transportadora, UF e cliente, com pendências.",
        "icone": "🚚",
        "arquivo": "COMPRAS/frete-outbound/app.py",
        "porta": 8508,
        "url": "https://dashboard-frete-outbound.streamlit.app",
        "url_local": "http://localhost:8508",
    },
    {
        "id": "obrigacoes_fiscais",
        "nome": "Obrigações Fiscais",
        "area": "fiscal",
        "descricao": "Apuração de impostos, guias e obrigações acessórias.",
        "icone": "🧾",
        "arquivo": "",
        "porta": None,
        "url": "https://dashfiscal.streamlit.app",
    },
    {
        "id": "fluxo_caixa",
        "nome": "Fluxo de Caixa",
        "area": "contabilidade",
        "descricao": "Entradas, saídas e projeção de caixa da empresa.",
        "icone": "💰",
        "arquivo": "",
        "porta": None,
        "url": "",
    },
    {
        "id": "pagamentos_cc",
        "nome": "Pagamentos por Centro de Custo",
        "area": "financeiro",
        "descricao": "Tudo o que foi pago no período, dividido por centro de custo (título, NF de entrada e rateio), com alertas de pagamentos sem CC.",
        "icone": "💸",
        "arquivo": "Financeiro/pagamentos-cc/app.py",
        "porta": 8507,
        "url": "https://dashboard-pagamentos-cc.streamlit.app",
        "url_local": "http://localhost:8507",
    },
    {
        "id": "vendas",
        "nome": "Vendas e Faturamento",
        "area": "comercial",
        "descricao": "Acompanhamento de vendas, metas e desempenho comercial.",
        "icone": "📈",
        "arquivo": "Pedidos/app.py",
        "porta": 8506,
        "url": "https://dashboard-pedidos.streamlit.app",
        "url_local": "http://localhost:8506",
    },
    {
        "id": "biorreator",
        "nome": "Biorreator P&D",
        "area": "industrial",
        "descricao": "Monitoramento de bateladas de biorreator: pH, OD, agitação e temperatura do laboratório de microbiologia.",
        "icone": "🧫",
        "arquivo": "Dashboards Biorreator P&D/app.py",
        "porta": 8504,
        "url": "https://biorreator-p-d.streamlit.app/",
        "url_local": "http://localhost:8504",
    },
    {
        "id": "producao",
        "nome": "Produção Industrial",
        "area": "industrial",
        "descricao": "Indicadores de produção, máquinas e eficiência fabril.",
        "icone": "🏭",
        "arquivo": "",
        "porta": None,
        "url": "",
    },
    {
        "id": "bioca2",
        "nome": "Produção e Perdas — BioCAZ",
        "area": "industrial",
        "descricao": "Produção, conformidade, perdas e impacto financeiro (Conformidade, Produção, Perdas e Financeiro).",
        "icone": "🧪",
        "arquivo": "Industrial/app.py",
        "porta": 8505,
        "url": "https://dashboardindustrial.streamlit.app/",
        "url_local": "http://localhost:8505",
    },
    {
        "id": "chamados_ti",
        "nome": "Chamados de T.I.",
        "area": "ti",
        "descricao": "KPIs dos chamados de TI da BIOCAZ: SLA, satisfação e atendimento.",
        "icone": "🖥️",
        "arquivo": "dashboard-chamados/app.py",
        "porta": 8502,
        "url": "https://dashboardchamadosti.streamlit.app",
        "url_local": "http://localhost:8502",
    },
    {
        "id": "infraestrutura_ti",
        "nome": "Infraestrutura de T.I.",
        "area": "ti",
        "descricao": "Disponibilidade, chamados e indicadores de tecnologia.",
        "icone": "💻",
        "arquivo": "",
        "porta": None,
        "url": "",
    },
]

# Quantidade de cards por linha no portal
CARDS_POR_LINHA = 3


def _esta_na_nuvem() -> bool:
    """Retorna True quando o portal está rodando em nuvem (Streamlit Cloud)."""
    try:
        import streamlit as st
        if hasattr(st, "secrets") and "API_TOKEN" in st.secrets:
            return True
    except Exception:
        pass
    return False


def url_do_dashboard(dashboard: dict) -> str:
    """Retorna a URL de acesso de um dashboard.

    Em nuvem usa a URL pública; localmente usa url_local (ou a porta).
    """
    na_nuvem = _esta_na_nuvem()
    url_publica = (dashboard.get("url") or "").strip()
    url_local = (dashboard.get("url_local") or "").strip()

    if na_nuvem:
        if url_publica:
            return url_publica
    else:
        if url_local:
            return url_local

    porta = dashboard.get("porta")
    if porta:
        return f"http://localhost:{porta}"
    return ""


def dashboards_por_area() -> dict[str, list[dict]]:
    """Agrupa os dashboards por área (slug)."""
    agrupados: dict[str, list[dict]] = {slug: [] for slug in AREAS}
    for dash in DASHBOARDS:
        agrupados.setdefault(dash["area"], []).append(dash)
    return agrupados


def dashboards_visiveis(areas_usuario: list[str]) -> dict[str, list[dict]]:
    """Filtra os dashboards pelas áreas liberadas para o usuário."""
    areas_liberadas = set(areas_usuario)
    agrupados = dashboards_por_area()
    return {
        slug: [d for d in dashboards if d["area"] in areas_liberadas]
        for slug, dashboards in agrupados.items()
    }
