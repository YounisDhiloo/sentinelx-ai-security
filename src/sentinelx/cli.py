"""Command-line interface for SentinelX flow scoring."""

from __future__ import annotations

import argparse
import pandas as pd
from sentinelx.detector import score_flows


def main() -> None:
    parser = argparse.ArgumentParser(description="Score network-flow CSV records for anomalies.")
    parser.add_argument("input", help="Input CSV file")
    parser.add_argument("--output", default="scored_flows.csv", help="Output CSV path")
    parser.add_argument("--contamination", type=float, default=0.08,
                        help="Expected outlier fraction (0 < value < 0.5)")
    args = parser.parse_args()

    flows = pd.read_csv(args.input)
    scored = score_flows(flows, contamination=args.contamination)
    scored.to_csv(args.output, index=False)
    print(f"Scored {len(scored)} flows; flagged {int(scored['is_anomaly'].sum())}.")
    print(f"Results written to: {args.output}")


if __name__ == "__main__":
    main()
