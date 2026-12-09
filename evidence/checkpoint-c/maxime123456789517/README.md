# Checkpoint C — maxime123456789517

## État
COMPLETE (mode `APPROVED_SAMPLE` utilisé pour les exécutions reproductibles ; connexion API Python `blpapi` LIVE non disponible depuis Codespaces).

## Preuves fournies
- `01_final_market_data.png` : exécution de `python3 src/main.py` avec le fournisseur `Bloomberg stage - APPROVED_SAMPLE` (AAPL `+6.48%`, SP500 `+2.15%`, performance relative `+4.33 percentage points`, 21 observations).
- `02_dash_dashboard.png` : dashboard Dash/Plotly complet alimenté via le snapshot partagé (`AAPL - Apple Inc.`, `SP500 - S&P 500`, période `2026-09-01 -> 2026-09-30`, KPI et courbe Base 100).
- `03_final_pull_request.png` : Pull Request #12 (`feat(bloomberg): implement approved sample provider`) relue et fusionnée (`Merged`) dans `main`.
- `04_reproducible_run.png` : clone neuf dans `/tmp` après le merge de la PR #16 (`requirements.txt` : `yfinance`, `dash`, `plotly`), création de l'environnement virtuel `.venv`, installation des dépendances et exécution de `python src/main.py`.

## Contributions & validations
- Auteur de la PR #12 (`bloomberg_provider`, mode `APPROVED_SAMPLE` et hook `LIVE` levant `NotImplementedError`).
- Reviewer, approbateur et mergeur de la PR #14 (`feature/dash-dashboard` de Loïc).
