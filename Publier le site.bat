@echo off
chcp 65001 >nul
setlocal
rem Publier le site Espace cours : double-clic. Essai sans rien envoyer : « Publier le site.bat --essai »
cd /d "%~dp0"
title Publier le site Espace cours

set "PY="
python --version >nul 2>nul && set "PY=python"
if not defined PY py -3 --version >nul 2>nul && set "PY=py -3"
if not defined PY (
  echo Python n'est pas installé sur cet ordinateur, ou Windows ne le trouve pas.
  echo Installez-le depuis python.org en cochant « Add python.exe to PATH »,
  echo ou demandez à Claude de vous aider. Rien n'a été publié.
  echo.
  pause
  exit /b 1
)

%PY% outils\publier.py %*
set "CODE=%ERRORLEVEL%"
echo.
pause
exit /b %CODE%
