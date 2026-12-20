@echo off
rem Tutulma - Windows'ta cift tiklayinca oyunu acar.
rem 1) Python'u bulur, yoksa izin isteyip kurar.
rem 2) Pygame yoksa ilk acilista oyun klasorune kurar.
rem 3) Oyunu komut penceresi olmadan baslatir.
setlocal
title Tutulma
cd /d "%~dp0"

set "PYEXE="
call :bul py -3
if not defined PYEXE call :bul python
if not defined PYEXE if exist "%LOCALAPPDATA%\Programs\Python\Python313\python.exe" set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python313\python.exe"
if defined PYEXE goto pygame

echo.
echo  Bu bilgisayarda Python bulunamadi. Oyun icin Python 3.10 ya da ustu gerekiyor.
where winget >nul 2>&1 || goto elle
choice /c EH /m " Python 3.13 simdi otomatik kurulsun mu"
if errorlevel 2 goto elle
winget install --id Python.Python.3.13 -e --scope user --silent --accept-package-agreements --accept-source-agreements
if exist "%LOCALAPPDATA%\Programs\Python\Python313\python.exe" set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python313\python.exe"
if not defined PYEXE goto elle

:pygame
rem Pygame zaten kuruluysa bu adim bir saniyede biter.
"%PYEXE%" -c "import oyun; oyun.pygame_hazirla()"
if errorlevel 1 (
    echo.
    echo  Pygame kurulamadi. Internet baglantisini kontrol edip tekrar dene.
    pause
    exit /b 1
)

set "PYW=%PYEXE:python.exe=pythonw.exe%"
if not exist "%PYW%" set "PYW=%PYEXE%"
start "" "%PYW%" oyun.py
exit /b 0

:bul
for /f "delims=" %%i in ('%* -c "import sys; print(sys.executable) if sys.version_info >= (3, 10) else None" 2^>nul') do set "PYEXE=%%i"
exit /b 0

:elle
echo.
echo  Python'u elle kurmak icin: Microsoft Store'u ac, "Python 3.13" arat ve Yukle'ye bas.
echo  Kurulum bitince bu dosyaya tekrar cift tikla.
pause
exit /b 1
