@echo off
cd /d "%~dp0"

if not exist venv (
    echo Criando ambiente virtual...
    python -m venv venv
)

call venv\Scripts\activate.bat

echo Instalando dependencias...
pip install -r requirements.txt --quiet

echo.
echo ============================================================
echo  Portal de Dashboards Biocaz - rodando localmente
echo  Primeiro acesso (se ainda nao existir nenhum usuario):
echo    usuario: admin
echo    senha:   admin123
echo ============================================================
echo.

streamlit run portal.py

pause
