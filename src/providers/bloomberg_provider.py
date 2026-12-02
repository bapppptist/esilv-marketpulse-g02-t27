"""Bloomberg provider: load approved sample observations and normalize them to MarketPulse canonical rows."""

import json
from pathlib import Path


BLOOMBERG_IDENTIFIERS = {
    "AAPL": "AAPL US Equity",
    "SP500": "SPX Index",
}

REQUIRED_OBSERVATION_FIELDS = {
    "observation_date",
    "open_value",
    "high_value",
    "low_value",
    "close_value",
    "volume_value",
}

CANDIDATE_SAMPLE_PATHS = [
    Path("data/sample/bloomberg_reference_sample.json"),
    Path("../data/sample/bloomberg_reference_sample.json"),
    Path(__file__).resolve().parents[2] / "data" / "sample" / "bloomberg_reference_sample.json",
]


def get_reference_sample_path():
    """Return the path to the approved Bloomberg reference JSON file."""
    for candidate in CANDIDATE_SAMPLE_PATHS:
        if candidate.exists():
            return candidate
    return CANDIDATE_SAMPLE_PATHS[-1]


def load_bloomberg_reference_sample(sample_path=None):
    """Load and parse the approved Bloomberg reference JSON payload."""
    path = Path(sample_path) if sample_path is not None else get_reference_sample_path()
    if not path.exists():
        raise FileNotFoundError(f"Approved Bloomberg reference sample not found: {path}")
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def find_reference_series(payload, provider_identifier):
    """Select the series matching provider_identifier in the JSON payload."""
    for series in payload.get("series", []):
        if series.get("provider_identifier") == provider_identifier:
            return series
    raise ValueError(f"Approved Bloomberg series not found: {provider_identifier}")


def validate_reference_series(series):
    """Validate structure, required fields, and unique dates before normalization."""
    if not isinstance(series, dict):
        raise ValueError("Series payload must be a dictionary.")

    canonical_ticker = series.get("canonical_ticker")
    if not isinstance(canonical_ticker, str) or not canonical_ticker.strip():
        raise ValueError("Series is missing a valid 'canonical_ticker'.")

    observations = series.get("observations")
    if not isinstance(observations, list) or len(observations) == 0:
        raise ValueError(f"Series '{canonical_ticker}' has no observations.")

    seen_dates = set()
    for index, obs in enumerate(observations):
        if not isinstance(obs, dict):
            raise ValueError(f"Observation at index {index} must be a dictionary.")

        missing = REQUIRED_OBSERVATION_FIELDS - set(obs.keys())
        if missing:
            raise ValueError(
                f"Observation at index {index} is missing required fields: {sorted(missing)}"
            )

        obs_date = obs["observation_date"]
        if obs_date in seen_dates:
            raise ValueError(f"Duplicate observation_date detected: {obs_date}")
        seen_dates.add(obs_date)


def normalize_reference_series(series):
    """Validate and convert a Bloomberg reference series into canonical MarketPulse rows."""
    validate_reference_series(series)
    ticker = series["canonical_ticker"]

    rows = []
    for obs in series["observations"]:
        rows.append({
            "date": str(obs["observation_date"]),
            "ticker": ticker,
            "open": float(obs["open_value"]),
            "high": float(obs["high_value"]),
            "low": float(obs["low_value"]),
            "close": float(obs["close_value"]),
            "volume": int(obs["volume_value"]),
        })
    return rows


def fetch_raw_bloomberg_history(provider_identifier):
    """Extension hook for an authorized live Bloomberg Terminal connection."""
    raise NotImplementedError("Live mode not currently active.")


def fetch_approved_sample_prices(provider_identifier, sample_path=None):
    """Load, find, and normalize prices from the approved Bloomberg sample."""
    payload = load_bloomberg_reference_sample(sample_path=sample_path)
    series = find_reference_series(payload, provider_identifier)
    return normalize_reference_series(series)


def fetch_bloomberg_prices(ticker, mode="APPROVED_SAMPLE", sample_path=None):
    """Fetch canonical observations for a MarketPulse ticker via Bloomberg."""
    if ticker not in BLOOMBERG_IDENTIFIERS:
        raise ValueError(
            f"Unknown MarketPulse ticker: {ticker}. "
            f"Expected one of {list(BLOOMBERG_IDENTIFIERS)}."
        )

    provider_id = BLOOMBERG_IDENTIFIERS[ticker]

    if mode == "APPROVED_SAMPLE":
        return fetch_approved_sample_prices(provider_id, sample_path=sample_path)
    if mode == "LIVE":
        _raw = fetch_raw_bloomberg_history(provider_id)
        raise NotImplementedError("Live mode not currently active.")
    raise ValueError(f"Unrecognized Bloomberg mode: {mode}")


def fetch_prices_for_ticker(ticker, mode="APPROVED_SAMPLE"):
    """Common provider entry point aligned with yahoo_provider.py."""
    return fetch_bloomberg_prices(ticker, mode=mode)
