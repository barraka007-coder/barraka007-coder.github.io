# github.io

## Lokální náhled

Ve Windows spusťte `spustit-nahled.bat` a otevřete stránku na adrese <http://127.0.0.1:8765/>. Okno serveru musí zůstat otevřené; pro ukončení jej zavřete nebo stiskněte Ctrl+C. Ke spuštění je potřeba Python 3.

Pokud se prohlížeč otevře dříve, než server nastartuje, obnovte stránku. Pro ruční spuštění použijte v tomto adresáři `python -m http.server 8765 --bind 127.0.0.1`.

Postup pro přidávání vtipů a jejich jazykových variant je v `assets/images/cartoons/README.md`.

## Jazykové verze a SEO

České stránky jsou v kořeni, odpovídající anglické stránky v adresáři `en/`. Jazykový přepínač používá přímé odkazy a funguje i bez JavaScriptu. Při změnách udržujte obě odpovídající verze, jejich metadata, strukturovaná data, sitemapu a `llms.txt` podle `SEO.md`. U přílohy je třeba udržovat galerii a překlady v obou souborech `priloha.html`.
