@echo off
echo.
echo ==========================================
echo   INSTALLATION DU GESTIONNAIRE DE BUDGET
echo ==========================================
echo.

echo 🔍 Verification de Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python n'est pas installe ou pas dans le PATH
    echo 💡 Installez Python depuis https://python.org
    pause
    exit /b 1
)

echo ✅ Python detecte
python --version

echo.
echo 📦 Installation des dependances...
echo.

pip install pandas>=2.0.0
if errorlevel 1 (
    echo ❌ Erreur lors de l'installation de pandas
    pause
    exit /b 1
)

pip install matplotlib>=3.7.0
if errorlevel 1 (
    echo ❌ Erreur lors de l'installation de matplotlib
    pause
    exit /b 1
)

pip install openpyxl>=3.1.0
if errorlevel 1 (
    echo ❌ Erreur lors de l'installation d'openpyxl
    pause
    exit /b 1
)

echo.
echo ✅ Toutes les dependances sont installees !
echo.

echo 🧪 Test de l'application...
python test_app.py

echo.
echo ==========================================
echo   INSTALLATION TERMINEE
echo ==========================================
echo.
echo 🚀 Pour lancer l'application :
echo    python main.py
echo.
echo 📚 Pour plus d'informations :
echo    Consultez le fichier README.md
echo.
pause
