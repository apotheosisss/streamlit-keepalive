# streamlit-keepalive

GitHub Action que visita mis dashboards de Streamlit Community Cloud cada 6 horas y los despierta si se durmieron por inactividad:

- [RapiMarket](https://rapimarket-ep3-grupo11.streamlit.app/) · [repositorio](https://github.com/apotheosisss/rapimarket-ep3)
- [StreamView](https://apotheosisss-streamview-ep1-visualizacionda-dashboardapp-f3aacs.streamlit.app/) · [repositorio](https://github.com/apotheosisss/StreamView_EP1_VisualizacionDatos)

Los días 1 y 15 de cada mes la tarea deja un commit en `ultimo_ping.txt`. GitHub apaga las tareas programadas de un repositorio público tras 60 días sin actividad, y ese commit lo evita.

Para agregar otro dashboard, sumar su URL a la lista `URLS` de `despertar.py`.
