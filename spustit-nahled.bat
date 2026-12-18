@echo off
cd /d "%~dp0"
echo Lokalni nahled: http://127.0.0.1:8765/
echo Pro ukonceni nahledu zavrete toto okno nebo stisknete Ctrl+C.
start "" "http://127.0.0.1:8765/"
python -m http.server 8765 --bind 127.0.0.1
pause
