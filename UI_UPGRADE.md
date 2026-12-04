# Control centre UI upgrade

- Professional dark navy/teal theme, neutral product branding, original animated refrigerated truck and avocado SVG illustration. No downloaded imagery or external asset dependencies.
- Visual-first fleet risk bars, priority rerouting cards, container KPIs and market value chart; detailed tables remain available.
- New Route Optimization Lab: exact Held–Karp TSP for a depot and up to nine markets, compared with the input-order closed tour. Distances are great-circle estimates, not road mileage. This is an experimental multi-stop planning feature, not the original arbitrage decision engine.
- Existing analytics and other navigation pages preserved; selected severity tables now have colored text.

## Upgrade an already working installation
Stop Streamlit with Ctrl+C. Back up the existing project. Copy the contents of this archive's AtmoSync folder over your existing AtmoSync folder, replacing matching files. Keep your existing `.venv`, `.env` and generated data. Then start from the project root with `.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py`. No additional dependencies introduced. Alternatively use START_ATMOSYNC.bat for a fresh installation.

## Validation
Two TSP tests passed (including brute force comparison); all Python sources parsed; original pandas pipeline produced 12 containers, 9 healthy, 3 at risk, 1 critical, 1 reroute and $56,685.38 estimated benefit. Streamlit is not installed in the build environment, so visual rendering and Windows startup need verification on your machine. Offline demo is unchanged. Simulated data and heuristic model limitations remain.
