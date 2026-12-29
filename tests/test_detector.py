import pandas as pd
import pytest

from sentinelx.detector import score_flows


def sample():
    return pd.DataFrame({
        "duration_ms": [10, 12, 9, 11, 13, 5000, 8, 14],
        "bytes": [400, 420, 390, 410, 430, 900000, 380, 440],
        "packets": [4, 4, 3, 4, 5, 900, 3, 5],
        "src_port": [51000, 51001, 51002, 51003, 51004, 1, 51005, 51006],
        "dst_port": [443, 443, 443, 80, 443, 4444, 80, 443],
    })


def test_scores_all_rows():
    result = score_flows(sample())
    assert len(result) == 8
    assert {"anomaly_score", "is_anomaly"} <= set(result.columns)
    assert set(result["is_anomaly"].unique()) <= {0, 1}


def test_missing_column_fails():
    with pytest.raises(ValueError, match="Missing required"):
        score_flows(sample().drop(columns=["dst_port"]))


def test_too_few_rows_fails():
    with pytest.raises(ValueError, match="At least 5"):
        score_flows(sample().head(4))
