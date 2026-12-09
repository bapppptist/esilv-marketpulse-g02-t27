Checkpoint C
Student
Name: Baptiste Caris
GitHub: @bapppptist
Status
COMPLETE

Contribution
TD09 - Branch: feature/bloomberg-field-mapping
Main commits: 93219f4, dd8c603
Pull Request: #11 (docs(bloomberg): document canonical field mapping), changes requested then approved by @theoblaisot27, merged
TD11 - Branch: feature/market-snapshot-cli
Main commit: 2086081
Pull Request: #13 (feat(orchestration): implement build_market_snapshot and cli summary), approved by @theoblaisot27, merged
- Reviewed Pull Request: #16 (chore(release): finalize reproducible MarketPulse release, @theoblaisot27), changes requested then approved and merged

##Work completed
Wrote docs/BLOOMBERG_FIELD_MAPPING.md (TD09): AAPL -> AAPL US Equity, SP500 -> SPX Index, 7 canonical fields and types. Built the shared market snapshot in src/main.py (TD11): build_market_snapshot() loads the instruments, fetches both Bloomberg series in APPROVED_SAMPLE mode, aligns the dates, computes returns, relative performance and base 100 series once, for both the CLI and the Dash dashboard. Added check_common_history() (ValueError when fewer than two common dates) and tests/validate_market_snapshot.py (0 and 1 common date refused, 2 accepted, real snapshot: 21 dates, AAPL +6.48 %, SP500 +2.15 %, relative +4.33 pts). Explored the Bloomberg Terminal (Splashtop, room A501): checked AAPL US Equity and SPX Index with DES and HP. The Python LIVE hook raises NotImplementedError from Codespaces, so the final provider mode is Bloomberg stage - APPROVED_SAMPLE.

Main difficulty
Understanding that an open Bloomberg Terminal session (remote desktop) does not give a Python API to Codespaces, and keeping the dashboard free of any financial recalculation.

Evidence
01_final_market_data.png
02_dash_dashboard.png
03_final_pull_request.png
- 04_reproducible_run.png (fresh clone in /tmp after PR #16, python -m venv .venv, pip install -r requirements.txt, python src/main.py)
