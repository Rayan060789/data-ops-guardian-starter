
import sys, pandas as pd
from great_expectations.core.batch import RuntimeBatchRequest
from great_expectations.data_context import BaseDataContext
import os, tempfile

if len(sys.argv) < 2:
    print("usage: python checks/run_checks.py <csv>"); sys.exit(1)
csv = sys.argv[1]
df = pd.read_csv(csv)

# Minimal in-memory GE context (ephemeral)
tmp = tempfile.mkdtemp()
context = BaseDataContext.create(project_root_dir=tmp)

batch_request = RuntimeBatchRequest(
    datasource_name="pandas",
    data_connector_name="runtime_data_connector",
    data_asset_name="sample",
    runtime_parameters={"batch_data": df},
    batch_identifiers={"default_identifier": "default_id"},
)

suite = context.create_expectation_suite("basic_suite", overwrite_existing=True)
# Simple expectations
from great_expectations.dataset import PandasDataset
pds = PandasDataset(df)
pds.expect_table_row_count_to_be_between(min_value=1)
pds.expect_column_values_to_not_be_null("id")
pds.expect_column_values_to_be_between("watch_seconds", min_value=0)

r = pds.validate()
print(r.statistics)

# Save basic JSON result
os.makedirs("results", exist_ok=True)
with open("results/validation.json", "w") as f:
    f.write(r.to_json_dict().__repr__())
print("Saved results/validation.json")
