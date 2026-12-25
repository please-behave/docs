# Ledger

The ledger stores everything that is reported in PostgreSQL and answers all
reads. Every installation with a cockpit needs it. The [gateway](gateway.md) and
the [collector](github-collector.md) write to it and the [cockpit](cockpit.md)
reads from it.

The ledger does not authenticate senders or users itself. Run it and its
database on a private network that only these three components reach.

## Configure the ledger

Use the container image of the
[ledger repository](https://github.com/please-behave/ledger).

| Variable | Default | Meaning |
| --- | --- | --- |
| `LEDGER_DATABASE_URL` | required | PostgreSQL connection URL, for the service and for `ledger migrate`. |
| `LEDGER_LISTEN_ADDRESS` | `0.0.0.0:8080` | Address to listen on. |
| `LEDGER_LOG` | `info` | Log filter, see [Logs](logs.md). |
| `LEDGER_OVERVIEW_HEARTBEAT_STALE_SECONDS` | `3600` | Age after which the collector's last sync counts as out of date. |
| `LEDGER_OVERVIEW_GRACE_SECONDS` | `3600` | Time a new commit may stay without a CI run. |
| `LEDGER_OVERVIEW_OVERDUE_STEP_SECONDS` | `0,86400,259200,604800` | Overdue steps after the grace period. |
| `LEDGER_VIEWER_ACCESS_MAX_AGE_SECONDS` | `86400` | Age after which stored repository access grants nothing. |

The `LEDGER_POLICY_*` limits and their defaults are in the
[policy registration contract](https://github.com/please-behave/ledger/blob/main/why/contracts/ingest/policy-registration.md).
Keep the limits for documents equal to the [gateway's](gateway.md#limits).

## Migrate the database and start the service

```sh
ledger migrate
ledger
```

`ledger migrate` applies the schema changes of its release, logs each and exits.
It works on an empty database and can be run again. Only this command changes the
schema; starting `ledger` never does.

## Upgrade

1. Run `ledger migrate` of the new release.
2. Start the new instances, then stop the old ones. Schema changes are made in
   two forward-only steps, so that releases can share the database during a
   rollout. A release cannot be undone by reverting migrations.

From a release before 2.0.0, run `ledger migrate` of release 2 first. A later
migration fails while a policy registration of that time has no policy state.

After start, the ledger fills in the background what older releases did not keep,
and the [histories](cockpit/operate.md#histories-and-retention-in-the-ledger) can
show lower numbers until it has finished. It logs its progress, resumes after a
restart and needs no step from you.

Upgrade the ledger before the components that need its newer features. A
[policy without a version](guides/make-rules-mandatory.md#register-the-policy), for
example, needs ledger 2.0.0 or later.

## Check readiness

`GET /healthz` returns `200 OK` while the process runs. Use `GET /readyz` before
routing traffic: it succeeds only when PostgreSQL is reachable and every
migration of this release is applied, and returns `503 Service Unavailable`
otherwise.

## Data and troubleshooting

The ledger deletes and expires nothing, so plan the database size for growth.

| Symptom | What to check |
| --- | --- |
| The service does not start | The log names the invalid setting. |
| `/readyz` answers `503` | The database URL and network, and whether `ledger migrate` of this release ran. |
| A read is rejected with `400` | A caller of the read API must name its viewer in the header `X-Viewer-Id`. |
| A user cannot sign in to the cockpit | Whether the collector delivers access within the maximum age. |

Lines at status 500 and above are logged as `ERROR`; see
[Follow a request](logs.md#follow-a-request). The interfaces for writing and
reading are defined by the
[ledger contracts](https://github.com/please-behave/ledger/tree/main/why/contracts).
