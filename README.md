# snapshot-retention-planner

Created and owned by Shoukhin.

Plan read-only calendar-bucket retention for backups, retaining latest snapshots plus daily, weekly and monthly representatives.

## Usage (Python 3.10+)

```sh
python tool.py snapshots.json --latest 2 --daily 7 --weekly 4 --monthly 6
python -m unittest -v
```

Example JSON input:

```json
[
  {
    "id": "sample-a",
    "utc": "2026-01-01T12:00:00Z"
  },
  {
    "id": "sample-b",
    "utc": "2026-01-02T12:00:00Z"
  }
]
```

This is a read-only planner. Input snapshot IDs must be unique and timestamps must be ISO 8601 UTC (Z or +00:00). Select newest N snapshots and the newest snapshot in each of the N most recent distinct UTC calendar days, ISO weeks and months represented in the inventory. The keep set is their union. This is bucket-count retention, not an age cutoff; missing calendar buckets are skipped. Identical timestamps are resolved by ascending ID. No files are deleted and no storage device is accessed. Review all prune candidates before acting; do not publish real inventory IDs.

## License
MIT. See LICENSE.
