"""Check that the CLI and the Dash dashboard show the same snapshot.

Run from the repository root:
    python3 tests/validate_cli_dash_consistency.py
"""
from math import isclose
from pathlib import Path
import sys

# Make the repository root importable (same trick as src/main.py)
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.main import build_market_snapshot
from src.dashboard import create_base_100_figure

# 1. One single snapshot, APPROVED_SAMPLE mode
snapshot = build_market_snapshot()
assert "APPROVED_SAMPLE" in snapshot["provider"], snapshot["provider"]

instrument = snapshot["instrument_base_100"]
benchmark = snapshot["benchmark_base_100"]

# 2. Both base 100 series share exactly the same dates
instrument_dates = [point["date"] for point in instrument]
benchmark_dates = [point["date"] for point in benchmark]
assert instrument_dates == benchmark_dates, "Base 100 dates differ"

# 3. Each series starts at 100
assert isclose(instrument[0]["value"], 100.0), instrument[0]
assert isclose(benchmark[0]["value"], 100.0), benchmark[0]

# 4. Relative performance = instrument return - benchmark return
assert isclose(
    snapshot["instrument_return"] - snapshot["benchmark_return"],
    snapshot["relative_performance"],
    abs_tol=1e-9,
), "Relative performance is inconsistent"

# 5. The Dash figure plots exactly the snapshot values (no recomputation)
fig = create_base_100_figure(snapshot)
assert len(fig.data) == 2, f"Expected 2 traces, got {len(fig.data)}"

for trace, series in zip(fig.data, [instrument, benchmark]):
    expected_x = [point["date"] for point in series]
    expected_y = [point["value"] for point in series]
    assert list(trace.x) == expected_x, f"{trace.name}: x differs"
    assert all(isclose(a, b) for a, b in zip(trace.y, expected_y)), f"{trace.name}: y differs"
    assert len(trace.y) == len(expected_y), f"{trace.name}: length differs"

print("CLI / Dash consistency OK")