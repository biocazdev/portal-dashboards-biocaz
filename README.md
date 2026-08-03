# Portal de Dashboards — BIOCAZ

Portal centralizador dos dashboards da empresa, segmentados por setor
(RH, Compras, Fiscal, Contabilidade, Comercial, Industrial e T.I.), com
controle de acesso individual por usuário.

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

## Usuários

O login é gerenciado pelo `auth.py`. Em nuvem, a lista de usuários
(`usuarios.xlsx`) é sincronizada com o repositório privado
`lealivh/Dash-GPE` via a secret `API_TOKEN`.
