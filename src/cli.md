# CLI

The CLI checks your repository against the rules in `.please/`. Start with
[Getting started](getting-started.md), write rules in the
[configuration guide](configuration.md), run and read them in
[Running rules](running-rules.md) and let Git run them with
[Git hooks](git-hooks.md). Use `please publish` in CI to send an attestation
to the [gateway](gateway.md). Use
`please record release` to [record a release](recording-releases.md) or
`please record deployment` to [record a deployment](recording-deployments.md).
For installation, see the [CLI releases](https://github.com/please-behave/cli/releases).

## Configure publication

Use an HTTP or HTTPS gateway origin, and HTTPS for a remote gateway. The
origin may have a port and a trailing slash. Credentials, queries, fragments
and paths other than `/` are invalid. For `please publish`, `--gateway-url`
takes precedence over the `PLEASE_GATEWAY_URL` environment variable.
Registration and fact commands require `--gateway-url`. See
[Report hook runs](git-hooks.md#report-hook-runs) for automatic delivery.

Set `PLEASE_AGENT` to include an agent in each attestation. The CLI copies
the value as supplied if it contains 1 to 256 Unicode characters without NUL
characters and omits the field otherwise.

Set `PLEASE_CONTEXT` to tell apart several runs of one execution point that
happen in parallel, for example the jobs of a CI matrix. The CLI copies the
value as supplied into each attestation if it contains 1 to 128 Unicode
characters without NUL characters and omits the field otherwise, at every
execution point. A single run needs no context and is reported without one.
The context never changes the local report or a verdict.

### Authenticate with GitHub OIDC

Starting with CLI v2.2.0, `please publish`, `please register`,
`please record release` and `please record deployment` authenticate
exclusively with GitHub OIDC. Grant the GitHub Actions job or workflow
`id-token: write`. If GitHub's token request environment is missing, the CLI
names the missing variable and points to this permission.

Add the [`[publish]` table](configuration.md#publish-settings) to
`.please/config.toml`. An empty table works with a matching `origin` for
commands that identify the checkout's repository.

The gateway operator must allow the workflow's repository and configure
the exact audience. For
`--gateway-url https://gateway.example.org:8443/`, the audience is
`https://gateway.example.org:8443`. The gateway requires the attestation's
[normalized repository identity](gateway.md#check-ingest-and-readiness) to
match the workflow's repository.

## Publish a report

In CI, run your rules and publish the saved report from the Git checkout root.

```sh
please run --at check
please publish --gateway-url https://gateway.example.org
```

The newest saved report must still be `CURRENT` according to `please status`.
Reports from `pre-commit` and `commit-msg` can be published without a saved
Git commit. All other reports require one. A current report with a `FAIL`
or `ERROR` verdict is also eligible for delivery. Explicitly publishing an
eligible report after automatic delivery creates a separate attestation without
the hook's `run_id`. See [Link hook runs to a commit](git-hooks.md#link-hook-runs-to-a-commit)
for the association that automatic hook reporting provides.

Each result carries its duration in milliseconds as `duration_ms`. A gateway
that supports it forwards the duration to the ledger; see
[Publish rule durations](reports.md#publish-rule-durations).

The gateway receives only the summary described in
[Evidence and its limits](overview.md#evidence-and-its-limits); captured
output, findings and explanations stay local. A successful `please publish`
exit confirms gateway acceptance. The saved
verification verdict stays as recorded by the run. On failure, read the CLI's
diagnostic for credential, rate limit, document, gateway, or connection errors.
The command exits with code 2 and leaves the report untouched. In CI, publish
explicitly after you capture the exit status of the run, also when the run
fails, and decide in your workflow how to treat a delivery failure.

See the [publish configuration contract](https://github.com/please-behave/cli/blob/main/why/contracts/configuration/project.md#publish-settings)
and [report contract](https://github.com/please-behave/cli/blob/main/why/contracts/report/document.md#publishing-evidence).

## Diagnose a failed delivery

Every diagnostic of `please publish`, `please register` and `please record`
that results from an exchange with the gateway ends with ` (reason=<code>)` or
` (reason=<code> request_id=<uuid>)`, starting with CLI v2.8.0. The exit status
stays `2`. Outcomes that the receipt reports for single items and errors that
arise before a request is sent carry no suffix.

```text
... (reason=invalid_document request_id=<uuid>)
```

The reason is the code that the gateway sent in the response header
`X-Reason`. The CLI uses its own code when the response has none, such as for
status `401`, which never carries a reason. The request ID is the ID that the
gateway wrote to its log. A transport failure has no request ID. Give the
request ID to the operator of the gateway, who can
[follow the request](logs.md#follow-a-request) through the logs.

The [Please Behave Action](#publish-from-github-actions) shows the reason and
the request ID when the CLI release it runs provides them, starting with
Action v2.2.0.

| Reason | What it means | What to do |
| --- | --- | --- |
| `gateway_unreachable` | The CLI got no answer or an unreadable one. CLI versions after v4.4.0 name the cause of a missing answer. | Check the gateway origin, the network and the proxy. A rejected TLS certificate can come from a proxy that inspects TLS. |
| `unauthorized` | The gateway answered `401`. | Check that the credential is valid and, for GitHub OIDC, that the repository is allowed. |
| `gateway_rejected` | Any other `4xx` status without a reason from the gateway. | Check the diagnostic and the gateway contract for the status. |
| `invalid_receipt` | The answer did not pass the receipt validation. | Ask the operator to check that CLI and gateway releases fit together. |
| `gateway_error` | Any other status without a reason from the gateway. | Retry, and ask the operator to look at the gateway log. |
| `invalid_json` | The body is not strict JSON. | Update the CLI and rerun. |
| `invalid_document` | The document violates its schema. | Fix the input that an earlier diagnostic names and update the CLI. |
| `oidc_required` | An API key was used where GitHub OIDC is required. | [Authenticate with GitHub OIDC](#authenticate-with-github-oidc). |
| `repository_mismatch` | The repository of the document differs from the verified GitHub OIDC repository. | Publish from the repository that the workflow runs in. |
| `source_mismatch` | A registered item names a source other than the verified repository. | Register only items of this repository. |
| `execution_point_not_allowed` | An API-key attestation has no execution points or one that is not allowed. | Use `pre-commit`, `commit-msg` or `pre-push`, or switch to GitHub OIDC. |
| `request_timeout` | The request deadline expired before the gateway forwarded the request. | Rerun, and ask the operator about the deadline if it repeats. |
| `body_too_large` | The body exceeds the size limit. | Reduce the size of the report or ask the operator about the limit. |
| `rate_limited` | The allowance of the sender is exhausted. | Wait and rerun, or spread the deliveries over time. |
| `ledger_unreachable`, `ledger_timeout`, `ledger_unexpected_response`, `signing_keys_unavailable`, `internal_error` | The gateway, its ledger or the GitHub signing keys failed. | The operator must look. Pass on the request ID. |

The authoritative tables are the
[gateway reasons](https://github.com/please-behave/gateway/blob/main/why/contracts/ingest/attestation.md#reasons-for-rejections)
(`gateway:CON-0001`) and the
[CLI diagnostic suffix](https://github.com/please-behave/cli/blob/main/why/contracts/release-facts/record.md#diagnostic-suffix)
(`cli:CON-0015`). The gateway sends reasons starting with Gateway v1.0.1.

## How the cockpit verifies rule results

The cockpit shows a result as **verified** when the ledger finds a registration
with the same rule identity, version, digest scheme and digest. The rule
identity consists of the source repository, the directory path within that
repository and the rule ID. The digest identifies the registered rule details.
Verification describes the match independently of the reported outcome, so a
failed check can be verified.

- **Unregistered** means the result carries no version or the ledger has no
  registration for that identity and version in the same digest scheme. Rules
  defined in your own project need a registration from your project's CI.
  A rule sourced only from a local path or file URL lacks a publishable identity.
- **Mismatch** means a registration exists for the identity and version, but
  the reported digest differs within the same scheme.

The ledger retains unverified results and checks them again when read. A later
matching registration can make an earlier result verified without republishing
the report. See [Register rule and Rule Set versions](registering-rules.md).
A `PASS` counts toward [Rule Set completeness](cockpit.md#understand-rule-set-completeness)
only when verified. To resolve an unverified result, see
[Why a result shows as unverified](versioning-rules.md#why-a-result-shows-as-unverified).

## Publish from GitHub Actions

Use [Please Behave Action v2.0.0 or later](https://github.com/please-behave/action/blob/main/docs/publishing.md)
with the [GitHub OIDC setup](#authenticate-with-github-oidc). Store the
gateway origin in the `PLEASE_GATEWAY_URL` secret and pass it to the
`gateway-url` input. Add this step after checkout in your workflow.

```yaml
- uses: please-behave/action@<action-commit-sha>
  with:
    version: v2.2.0
    checks-only: 'true'
    gateway-url: ${{ secrets.PLEASE_GATEWAY_URL }}
```

Replace the Action reference with the full commit SHA of the release you use.

To tell apart parallel runs of one execution point, set the optional `context`
input. The action exports it as `PLEASE_CONTEXT` for the run, the summary and
`please publish`. Leave it out for a single run. This job reports the
`release` execution point once for each JDK of a matrix:

```yaml
jobs:
  release-candidate:
    strategy:
      matrix:
        jdk: ['17', '21', '25']
    steps:
      - uses: please-behave/action@<action-commit-sha>
        with:
          version: v2.4.0
          execution-point: release
          gateway-url: ${{ secrets.PLEASE_GATEWAY_URL }}
          context: jdk-${{ matrix.jdk }}
```

The cockpit lists the three attestations as three rows that differ in their
[context](cockpit.md#read-the-context-of-a-run). Without a matrix, the same job
runs without `context`.

The action attempts delivery after a run saves a report, including runs with
a `FAIL` or `ERROR` verdict. Delivery failures generate a warning and a job
summary entry. Set `publish-required: 'true'` to make a delivery failure fail
an otherwise successful action step. An obsolete authentication field is a
configuration error and fails the step regardless of that setting.

### Link the Job Summary to the cockpit

Starting with Please Behave Action v2.5.0, `cockpit-links` defaults to `'false'`.
To opt in, set the GitHub Actions configuration variable `PLEASE_COCKPIT_URL`
in the repository or its organization. Use an HTTP or HTTPS origin such as
`https://cockpit.example.org`, without credentials, a path, query or fragment.

> In a public repository, the Job Summary exposes the cockpit address to anyone
> who opens it, even when the cockpit itself requires sign-in.

In a workflow that calls the Action directly, add these settings to the Action step.

```yaml
- uses: please-behave/action@<action-commit-sha>
  env:
    PLEASE_COCKPIT_URL: ${{ vars.PLEASE_COCKPIT_URL }}
  with:
    cockpit-links: 'true'
```

If your CI calls the repository catalog's `ci-check.yml` or
`ci-check-private.yml`, set the boolean `cockpit-links: true` under `with`
on the calling job. The reusable workflow passes the caller's variable to
the Action only when links are enabled.

The summary links each rule name that has a publishable identity and version.
A commit link appears when the Action successfully delivers the attestation.
If the address is missing or invalid, the summary shows a note and omits the
links. The step outcome stays the same. If you need to sign in, the cockpit
[returns you to the linked page](cockpit.md#read-the-repository-dashboard).
