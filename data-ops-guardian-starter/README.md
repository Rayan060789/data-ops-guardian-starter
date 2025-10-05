
# data-ops-guardian
Data reliability + observability toolkit: data quality checks (Great Expectations), traces (OpenTelemetry), and a Go CLI to run checks and open dashboards.

## Quickstart
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# Run sample checks on a CSV
python checks/run_checks.py data/sample.csv
# Build CLI (Go)
go build -o guardian cli-go/cmd/guardian/main.go
./guardian help
```
