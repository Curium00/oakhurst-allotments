# Oakhurst Allotments

A small Flask service for the allotment committee: search plots, read committee reports,
export a plot's tool-shed bookings, and send people back after signing in at the hall.
Sample data only (`data/plots.sql`).

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m pytest
```

| Endpoint | What it does |
|---|---|
| `GET /plots?q=leeks` | plots whose holder or crop matches |
| `GET /reports/2026/agm-minutes.txt` | a committee report from `reports/` |
| `GET /plots/A01/bookings.csv` | that plot's tool-shed bookings as CSV |
| `POST /login?next=plots` | after sign-in, back to a known page (`home` or `plots`) |

`deploy/backup.sh` copies the database to the village hall server every night.

## Open issue #12: security review before the service goes public

The committee wants the repository public and the service on the hall's network by January.
Before that:

1. Turn on GitHub's security features for the repository: the dependency graph, Dependabot
   alerts and security updates, secret scanning with push protection, and CodeQL code scanning.
2. Fix everything they report, with a test for each code fix.
3. Re-run the scans and show nothing is left open.
