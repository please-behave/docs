# Gateway

The gateway is the only public entry for data: it authenticates senders such as
the [CLI](cli.md), validates what they send and forwards it to the
[ledger](ledger.md). You need it as soon as results leave a developer's machine
or a CI job. It stores nothing and never retries.

## Install and configure

Run the container image of the
[gateway repository](https://github.com/please-behave/gateway) with network
access to the ledger, behind HTTPS for remote senders. The gateway exits at
start when a setting is invalid.

| Variable | Default | Meaning |
| --- | --- | --- |
| `GATEWAY_LEDGER_URL` | required | HTTP or HTTPS origin of the ledger, such as `http://ledger:8080`, without credentials. |
| `GATEWAY_BIND_ADDR` | `0.0.0.0:8080` | Address to listen on. |
| `GATEWAY_API_KEYS` | empty | [Sender keys](#issue-and-rotate-sender-keys). Empty disables API keys. |
| `GATEWAY_GITHUB_OIDC_REPOSITORIES` | empty | Allowed repositories as `owner/name` or `owner/*`, separated by commas. Empty disables GitHub OIDC. |
| `GATEWAY_GITHUB_OIDC_AUDIENCE` | required with OIDC | Audience that the token must name, compared exactly. |
| `GATEWAY_LOG` | `info` | Log filter, see [Logs](logs.md). |

### Limits

| Variable | Default | Meaning |
| --- | --- | --- |
| `GATEWAY_MAX_BODY_BYTES` | `1048576` | Largest accepted request body. |
| `GATEWAY_REQUEST_TIMEOUT_MS` | `30000` | Longest request, including the ledger exchange. Connecting to the ledger takes at most five seconds. |
| `GATEWAY_RATE_LIMIT_PER_MINUTE` | `60` | Requests per API key or OIDC repository and gateway instance. Above it the answer is `429` with `Retry-After`. |

The six `GATEWAY_POLICY_MAX_*` limits for policy documents and their defaults are
in the
[policy registration contract](https://github.com/please-behave/gateway/blob/main/why/contracts/ingest/policy-registration.md).
Keep them equal to the [ledger's](ledger.md#configure-the-ledger).

## Authorize submissions

| Credential | May send |
| --- | --- |
| API key, for developers and agents | Attestations whose execution points are all from `pre-commit`, `commit-msg` and `pre-push`, [push records](git-hooks.md#link-hook-runs-to-a-commit) and commit links. |
| [GitHub OIDC](cli.md#authenticate-with-github-oidc), for CI | Everything above, attestations at `check` and other points, registrations of rules, Rule Sets, policies and deployment targets, and release and deployment facts. |

An API key that sends something else receives `403 Forbidden`. The repository in
an attestation, push record, registration or release must match the verified
repository of an OIDC sender; deployments may name any deployed repository.

## Issue and rotate sender keys

Choose a sender label and run the key generator.

```sh
gateway keygen example-agent
```

The command prints a random bearer key once and a configuration entry
`<sender>:<SHA-256 hex hash>`, and stores nothing. Give the bearer key to the
sender. Set `GATEWAY_API_KEYS` to the comma-separated entries on every gateway
instance. The matching label becomes the sender.

To rotate a key, add a new entry with the same label on all instances, switch the
sender to the new key, then remove the old entry.

## Check ingest and readiness

`GET /healthz` reports that the process runs. `GET /readyz` reports that the
configuration is valid. Neither contacts the ledger or GitHub, so both succeed
during their outage.

The gateway returns `201 Created` once the ledger confirms. It lowercases the
repository identity. An attestation at `check` must name a commit. See the
[ingest contract](https://github.com/please-behave/gateway/blob/main/why/contracts/ingest/attestation.md)
for formats and error responses.

## Upgrade and troubleshoot

The gateway keeps no data, so replace instances one by one. Upgrade the ledger
before the gateway when a feature needs a newer ledger.

| Answer to a sender | What to check |
| --- | --- |
| `401` | The key or OIDC setup. The answer carries no reason, so credentials cannot be probed. |
| `403` | What the credential may send, and the repository match. |
| `429` | The rate limit. |
| `502` | The gateway log; the ledger answered unexpectedly. |
| `503` | The ledger is unreachable or fails, or GitHub's signing keys cannot be read. |
| `504` | The ledger did not answer in time. |

Every answer other than `2xx` and `401` carries a reason code, and each response
has a request ID. See [Diagnose a failed delivery](cli.md#diagnose-a-failed-delivery)
and [Trace one failed delivery](logs.md#trace-one-failed-delivery).
