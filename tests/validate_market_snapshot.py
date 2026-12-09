from math import isclose
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.analytics import align_series
from src.main import build_market_snapshot, check_common_history


def expect_value_error(a, b, label):
    a_aligned, b_aligned = align_series(a, b)
    try:
        check_common_history(a_aligned, b_aligned)
    except ValueError as exc:
        print(f"OK  {label} -> ValueError: {exc}")
    else:
        raise AssertionError(f"{label}: ValueError expected")


# 0 date commune -> refusé
a = [{"date": "2026-11-18", "close": 100}]
b = [{"date": "2026-11-19", "close": 200}]
expect_value_error(a, b, "0 common date")

# 1 date commune -> refusé
a = [{"date": "2026-11-18", "close": 100}, {"date": "2026-11-19", "close": 101}]
b = [{"date": "2026-11-19", "close": 200}, {"date": "2026-11-20", "close": 201}]
expect_value_error(a, b, "1 common date")

# 2 dates communes -> accepté
a = [{"date": "2026-11-18", "close": 100}, {"date": "2026-11-19", "close": 110}]
b = [{"date": "2026-11-18", "close": 200}, {"date": "2026-11-19", "close": 210}]
a_aligned, b_aligned = align_series(a, b)
check_common_history(a_aligned, b_aligned)
print("OK  2 common dates -> accepted")

# Cas réel : snapshot APPROVED_SAMPLE
snapshot = build_market_snapshot()
expected_keys = {
    "provider", "lookback", "interval", "instrument", "benchmark",
    "instrument_return", "benchmark_return", "relative_performance",
    "instrument_base_100", "benchmark_base_100",
}
assert set(snapshot) == expected_keys, set(snapshot) ^ expected_keys
assert snapshot["provider"] == "Bloomberg stage - APPROVED_SAMPLE"
assert len(snapshot["instrument_base_100"]) == len(snapshot["benchmark_base_100"]) == 21
assert isclose(
    snapshot["instrument_return"] - snapshot["benchmark_return"],
    snapshot["relative_performance"],
    abs_tol=1e-9,
)
print("OK  real snapshot:", snapshot["provider"], "-", len(snapshot["instrument_base_100"]), "common dates")

print("All snapshot checks passed")
