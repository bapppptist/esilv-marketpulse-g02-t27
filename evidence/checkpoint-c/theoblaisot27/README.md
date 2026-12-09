Checkpoint C
Student
Name: Théophile Blaisot
GitHub: @theoblaisot27
Status
COMPLETE

Contribution
TD12 - Branch: feature/release-td12 (renamed from feature/release-and-evidence, already used for Maxime's evidence)
Main commits: 787081d, 2dc64b6
Pull Request: #16 (chore(release): finalize reproducible MarketPulse release), changes requested then approved by @bapppptist, merged
Reviewed Pull Request: #13 (feat(orchestration): implement build_market_snapshot and cli summary, @bapppptist), approved with a line comment on check_common_history(), merged
Work completed
Finalized the reproducible release (TD12). requirements.txt now lists only the direct external dependencies (yfinance, dash, plotly): no standard library modules, no pip freeze, no blpapi. Added tests/validate_cli_dash_consistency.py: builds one snapshot in APPROVED_SAMPLE mode and checks that both base 100 series share the same dates, start at 100, that relative performance = instrument return - benchmark return (abs_tol 1e-9), and that the Dash figure from create_base_100_figure() plots exactly the snapshot dates and values. Added a "MarketPulse - release" section to README.md (result, installation, commands, data modes, tests, limits). Tested the release in a fresh environment (clone in /tmp, new venv, pip install -r requirements.txt, python src/main.py). Reviewed PR #13: checked the CLI output, the snapshot tests, no computation at import, check_common_history() right after align_series(), and the changed files.

Main difficulty
Keeping the release PR limited to release files: the branch name feature/release-and-evidence was already used on the remote for evidence, so I renamed my local branch instead of pulling or forcing, and kept the evidence folders out of the release commit.

Evidence
01_final_market_data.png
02_dash_dashboard.png
03_final_pull_request.png
04_reproducible_run.png (fresh clone in /tmp, python -m venv .venv, pip install -r requirements.txt, python src/main.py)