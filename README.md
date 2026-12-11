# snapshot-retention-planner

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Plan which backup snapshots to retain across daily, weekly and monthly calendar buckets.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | UTC snapshot inventory and retention counts |
| Output | Keep and prune candidate plan |
| Limits | Never deletes files; missing calendar buckets are skipped and candidates require review. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py snapshots.json --latest 2 --daily 7 --weekly 4 --monthly 6
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Backup #Python #Retention #Snapshot #Storage #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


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
