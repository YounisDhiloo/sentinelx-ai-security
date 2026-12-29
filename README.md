# SentinelX AI Security

A small, reproducible Python toolkit for exploring network-flow anomaly detection with machine learning.

> **Status:** Early-stage educational prototype. It is not a production SIEM, IDS, or replacement for network security controls.

## What it does

- Loads flow-style network telemetry from CSV.
- Trains an Isolation Forest model on numeric traffic features.
- Scores flows and exports suspected anomalies to a new CSV.
- Includes a small synthetic dataset and automated tests.

## Requirements

- Python 3.10+
- Dependencies are declared in `pyproject.toml`.

## Quick start

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

python -m pip install -e ".[dev]"
python -m sentinelx.cli examples/sample_flows.csv --output scored_flows.csv
```

The output contains the original columns plus `anomaly_score` and `is_anomaly`. A value of `1` in `is_anomaly` means the model flagged that row for review; it is not proof of malicious activity.

## CSV format

The input must include these numeric columns:

- `duration_ms`
- `bytes`
- `packets`
- `src_port`
- `dst_port`

See [`examples/sample_flows.csv`](examples/sample_flows.csv).

## Python usage

```python
import pandas as pd
from sentinelx.detector import score_flows

flows = pd.read_csv("examples/sample_flows.csv")
scored = score_flows(flows)
print(scored[scored["is_anomaly"] == 1])
```

## Development

```bash
python -m pip install -e ".[dev]"
pytest
```

Contributions are welcome. Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) and open an issue before large changes.

## Responsible use

Use only telemetry you are authorized to collect and analyze. Avoid committing packet captures, real IP addresses, credentials, personal data, or organization-confidential logs. This prototype uses synthetic example data.

## Roadmap

- [ ] Add more public synthetic flow datasets and documented benchmarks.
- [ ] Compare Isolation Forest with additional anomaly-detection baselines.
- [ ] Add configurable feature selection and input validation.
- [ ] Improve model evaluation and explainability.
- [ ] Add CI across supported Python versions.

## License

MIT. See [`LICENSE`](LICENSE).
