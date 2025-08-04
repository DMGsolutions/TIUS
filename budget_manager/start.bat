@echo off
echo.
echo ==========================================
echo      GESTIONNAIRE DE BUDGET
echo ==========================================
echo.

echo 🚀 Lancement de l'application...
echo.

python main.py

if errorlevel 1 (
    echo.
    echo ❌ Erreur lors du lancement
    echo 💡 Verifiez que les dependances sont installees :
    echo    - Executez install.bat
    echo    - Ou : pip install -r requirements.txt
    echo.
    pause
)

echo.
echo 👋 Application fermee
pause
