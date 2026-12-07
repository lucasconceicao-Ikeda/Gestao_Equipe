# Formata, verifica o código e roda os testes. Uso (na raiz do projeto, com o .venv ativo):
#   .\scripts\qualidade.ps1
ruff format .
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
ruff check .
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
python manage.py test
exit $LASTEXITCODE
