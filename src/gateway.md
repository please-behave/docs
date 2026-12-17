# Gateway

The gateway receives attestations from senders such as the [CLI](cli.md)
and forwards them to the [ledger](ledger.md). Set `GATEWAY_LEDGER_URL` to the
ledger's HTTP or HTTPS origin, for example `https://ledger.example.org`.
See the [gateway repository](https://github.com/please-behave/gateway) for the
container image and other settings. Set `GATEWAY_LOG` to change the log
filter, as [Logs](logs.md) describes.

## Authorize submissions

Starting with Gateway v0.10.1, an API key authorizes attestations with at
least one execution point, all drawn from `pre-commit`, `commit-msg` and
`pre-push`. An API-key attestation with an empty or omitted list or any
other point receives `403 Forbidden`. API-key submissions of rule, Rule Set
or deployment target registrations and release or deployment facts also
receive `403 Forbidden`. Those submissions require
[GitHub OIDC](cli.md#authenticate-with-github-oidc).
Gateway v0.11.0 also accepts commit links at `POST /v1/commit-links` with an
API key. Older CLIs send them from `post-commit`, so the endpoint remains.

Starting with Gateway v2.3.0, `POST /v1/pushes` accepts the
[push record](git-hooks.md#link-hook-runs-to-a-commit) that the CLI sends at
`pre-push`, with an API key or GitHub OIDC. A push record is not an attestation,
so the execution point rule for API keys does not apply. The gateway forwards
it to the ledger with the authenticated sender; the ledger must be v1.22.0 or
later.

## Issue and rotate sender keys

Choose a sender label and run the key generator.

```sh
gateway keygen example-agent
```

The command prints a random bearer key and a configuration entry in the form
`<sender>:<SHA-256 hex hash>`. Give the bearer key to the sender. Set
`GATEWAY_API_KEYS` to the comma-separated configuration entries on every
gateway instance. The gateway uses the matching entry's label as the sender.
An empty list leaves ingest without an authorized key.

To rotate a key, generate a new key with the same sender label and add its
entry alongside the old one on all instances. Switch the sender to the new
key, then remove the old entry from all instances.

## Check ingest and readiness

An attestation may include a commit and an agent. If its execution points
include `check`, the commit is required. The gateway uses the same
[lowercase repository identity](configuration.md#publish-settings)
for both authentication methods. Previously stored attestations retain
their original identities and can appear under a separate repository if
their case differs.

The gateway returns `201 Created` and the attestation ID after the ledger
confirms creation. See the [ingest contract](https://github.com/please-behave/gateway/blob/main/why/contracts/ingest/attestation.md)
for the request format and error responses.

`GET /readyz` confirms that the gateway loaded valid configuration.
It can succeed during a ledger outage.
