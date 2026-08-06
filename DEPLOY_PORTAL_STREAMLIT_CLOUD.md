# Publicação do Portal de Dashboards — Streamlit Community Cloud

> **Situação atual (ago/2026):** todos os apps estão publicados sob a conta
> GitHub **`biocazdev`**. URLs finais:
> **Portal** → https://dashboards-biocaz.streamlit.app · **GPE** →
> https://dash-gpe.streamlit.app · **Compras** →
> https://dashboard-suplly.streamlit.app · **Chamados** →
> https://dashboardchamadosti.streamlit.app · **Biorreator P&D** →
> https://biorreator-p-d.streamlit.app

## 1. Visão Geral

O portal centraliza os dashboards da empresa. Para que **outros usuários**
acessem pela internet, o portal precisa ser publicado no **Streamlit
Community Cloud**. Os dashboards já estão publicados:

| Aplicação | Repositório | Arquivo | URL pública |
|---|---|---|---|
| Portal de Dashboards | biocazdev/portal-dashboards-biocaz | `portal.py` | https://dashboards-biocaz.streamlit.app |
| Gestão de Pessoas (GPE) | biocazdev/Dash-GPE | `GPE.py` | https://dash-gpe.streamlit.app |
| Compras e Suprimentos | biocazdev/dashboard-compras | `app.py` | https://dashboard-suplly.streamlit.app |
| Chamados de T.I. | biocazdev/dashboard-chamados-ti | `app.py` | https://dashboardchamadosti.streamlit.app |
| Biorreator P&D | biocazdev/Biorreator-P-D | `app.py` | https://biorreator-p-d.streamlit.app |

> **Importante:** o portal usa um repositório **público** de propósito
> (`portal-dashboards-biocaz`), pois o plano gratuito do Streamlit Cloud
> permite apenas **1 app privado por workspace** (ocupado pelo GPE). Os
> **usuários** continuam armazenados no repositório privado
> `biocazdev/Dash-GPE`, acessado via `API_TOKEN`.

O portal **linka** os dashboards pelas URLs públicas definidas no
`areas_dashboards.py` (campo `url`). Em execução local, usa o campo
`url_local` automaticamente.

---

## 2. Pré-requisitos

- Conta no [Streamlit Cloud](https://share.streamlit.io) conectada ao GitHub.
- O repositório público `biocazdev/portal-dashboards-biocaz` criado no GitHub
  (contém apenas o código do portal).
- Acesso de escrita ao repositório `biocazdev/Dash-GPE`.
- Um token do GitHub com permissão **contents: write** para o repositório
  `biocazdev/Dash-GPE` (o `auth.py` usa esse token para salvar o
  `usuarios.xlsx` em nuvem).

---

## 3. Passo a Passo

### 3.1 Criar o app do portal

1. Acesse https://share.streamlit.io e clique em **Create app**.
2. Selecione o repositório `biocazdev/portal-dashboards-biocaz`.
3. Branch: `main`.
4. Main file: `portal.py`.
5. Clique em **Deploy**.

O Streamlit gerará uma URL, por exemplo:
`https://dashboards-biocaz.streamlit.app` (nome definido na conta).

### 3.2 Configurar os Secrets

No app do portal, vá em **Settings → Secrets** e adicione:

```toml
API_TOKEN = "token_github_com_escrita_no_Dash-GPE"
ADMIN_USER = "admin"
ADMIN_PASSWORD = "senha_do_admin"
```

- `API_TOKEN` é obrigatório: permite o login persistente (o `auth.py`
  sincroniza o `usuarios.xlsx` com o repositório).
- `ADMIN_USER` / `ADMIN_PASSWORD`: criam o administrador padrão caso não
  exista nenhum.

> O mesmo `API_TOKEN` já deve estar configurado nos demais apps. Como todos
> usam o mesmo repositório, **portal e dashboards compartilham os mesmos
> usuários**.

### 3.3 Configurar as URLs públicas

O `areas_dashboards.py` já vem com as URLs públicas:

```python
"url": "https://dash-gpe.streamlit.app"               # campo público
"url_local": "http://localhost:8501"                  # usado só localmente
```

- Localmente o portal usa `url_local` (testes no notebook).
- Em nuvem usa `url` (campo público).

### 3.4 Dependências

O `requirements.txt` da raiz já cobre o portal (`streamlit==1.60.0`,
`starlette==1.3.1`, `openpyxl`, `requests`). Nenhuma alteração é necessária.

> `starlette==1.3.1` evita o erro de inicialização
> `TypeError: GZipResponder.__init__() missing 1 required keyword-only
> argument: 'thread_minimum_size'` (incompatibilidade do `starlette>=1.4.0`
> com o Streamlit 1.60.0).

---

## 4. Teste Final

1. Abra a URL pública do portal e faça login com o usuário administrador.
2. Confira que os setores e dashboards aparecem.
3. Clique em **Gestão de Pessoas** → deve abrir `dash-gpe.streamlit.app`.
4. Clique em **Compras e Suprimentos** → deve abrir `dashboard-suplly.streamlit.app`.
5. Clique em **Chamados de T.I.** → deve abrir `dashboardchamadosti.streamlit.app`.
6. Clique em **Industrial → Biorreator P&D** → deve abrir
   `biorreator-p-d.streamlit.app`.
7. Cadastre um usuário comum, libere um setor e valide que ele vê somente
   o que foi liberado.

---

## 5. Observações

- **Usuários em nuvem:** o `usuarios.xlsx` é sincronizado com o GitHub via
  `API_TOKEN`. Ao publicar, os usuários existentes já estarão disponíveis.
- **Senha do admin:** se já existir um administrador no `usuarios.xlsx`,
  o `ADMIN_PASSWORD` dos Secrets não sobrescreve — use a tela de
  Administração para gerenciar senhas.
- **Atualizações:** novos commits no `main` do
  `biocazdev/portal-dashboards-biocaz` publicam o portal automaticamente.
- **Alternativa:** existe o `publicar_cloud_run.ps1` (Google Cloud Run) caso
  o Streamlit Cloud não seja a opção desejada.

---

## 6. Suporte

**Desenvolvido por:** Lealdo De Oliveira
**Repositório:** https://github.com/biocazdev/portal-dashboards-biocaz
