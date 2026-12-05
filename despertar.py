"""Visita los dashboards de Streamlit Community Cloud y los despierta si están dormidos."""
import sys
from datetime import datetime, timezone
from playwright.sync_api import sync_playwright

URLS = [
    "https://rapimarket-ep3-grupo11.streamlit.app/",
    "https://apotheosisss-streamview-ep1-visualizacionda-dashboardapp-f3aacs.streamlit.app/",
]
BOTON = "Yes, get this app back up!"

fallos = 0
with sync_playwright() as p:
    navegador = p.chromium.launch()
    for url in URLS:
        pagina = navegador.new_page()
        try:
            pagina.goto(url, wait_until="domcontentloaded", timeout=90_000)
            pagina.wait_for_timeout(8_000)
            boton = pagina.get_by_role("button", name=BOTON)
            if boton.count() and boton.first.is_visible():
                boton.first.click()
                print(f"DORMIDA -> despertando: {url}")
                pagina.wait_for_timeout(60_000)
                if pagina.get_by_role("button", name=BOTON).count():
                    print(f"  sigue dormida: {url}")
                    fallos += 1
                else:
                    print(f"  despierta: {url}")
            else:
                print(f"OK (despierta): {url}")
        except Exception as e:  # noqa: BLE001
            print(f"ERROR en {url}: {e}")
            fallos += 1
        finally:
            pagina.close()
    navegador.close()

with open("ultimo_ping.txt", "w", encoding="utf-8") as f:
    f.write(datetime.now(timezone.utc).isoformat() + "\n")
sys.exit(1 if fallos else 0)
