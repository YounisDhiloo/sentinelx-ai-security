"""Network-flow anomaly scoring using an Isolation Forest baseline."""

from __future__ import annotations

import pandas as pd
from sklearn.ensemble import IsolationForest

DEFAULT_FEATURES = ["duration_ms", "bytes", "packets", "src_port", "dst_port"]


def score_flows(
    flows: pd.DataFrame,
    *,
    features: list[str] | None = None,
    contamination: float = 0.08,
    random_state: int = 42,
) -> pd.DataFrame:
    """Return a copy of *flows* with anomaly_score and is_anomaly columns.

    This is an unsupervised baseline. Scores are relative to the supplied
    dataset and must not be interpreted as proof of compromise.
    """
    selected = features or DEFAULT_FEATURES
    missing = [column for column in selected if column not in flows.columns]
    if missing:
        raise ValueError(f"Missing required feature columns: {', '.join(missing)}")
    if len(flows) < 5:
        raise ValueError("At least 5 flow records are required.")

    numeric = flows[selected].apply(pd.to_numeric, errors="coerce")
    if numeric.isna().any().any():
        raise ValueError("Feature columns must contain valid numeric values.")
    if not 0.0 < contamination < 0.5:
        raise ValueError("contamination must be greater than 0 and less than 0.5")

    model = IsolationForest(
        n_estimators=200,
        contamination=contamination,
        random_state=random_state,
    )
    model.fit(numeric)
    result = flows.copy()
    result["anomaly_score"] = -model.decision_function(numeric)
    result["is_anomaly"] = (model.predict(numeric) == -1).astype(int)
    return result
