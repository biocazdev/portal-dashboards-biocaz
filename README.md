# Portal de Dashboards — BIOCAZ

Portal centralizador dos dashboards da empresa, segmentados por setor
(RH, Compras, Fiscal, Contabilidade, Comercial, Industrial e T.I.), com
controle de acesso individual por usuário.

**Publicado em:** https://dashboards-biocaz.streamlit.app
**Repositório:** https://github.com/biocazdev/portal-dashboards-biocaz (público)

## Rodar localmente

```bash
pip install -r requirements.txt
streamlit run portal.py
```

## Publicação

Veja o guia em `DEPLOY_PORTAL_STREAMLIT_CLOUD.md`.

## Configuração de setores e dashboards

Edite `areas_dashboards.py`:

- `AREAS`: setores do portal (ícone e cor).
- `DASHBOARDS`: lista dos dashboards com nome, setor, descrição e URLs
  (`url` = pública, `url_local` = local).

URLs públicas atuais dos dashboards:

| Dashboard | URL |
|---|---|
| Gestão de Pessoas (GPE) | https://dash-gpe.streamlit.app |
| Compras e Suprimentos | https://dashboard-suplly.streamlit.app |
| Chamados de T.I. | https://dashboardchamadosti.streamlit.app |
| Biorreator P&D | https://biorreator-p-d.streamlit.app |

## Usuários

O login é gerenciado pelo `auth.py`. Em nuvem, a lista de usuários
(`usuarios.xlsx`) é sincronizada com o repositório privado
`biocazdev/Dash-GPE` via a secret `API_TOKEN`.
