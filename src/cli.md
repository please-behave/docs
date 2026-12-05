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

## How the cockpit verifies rule results

The cockpit shows a result as **verified** when the ledger finds a registration
with the same rule identity, version and digest. The rule identity consists of
the source repository, the directory path within that repository and the rule
ID. The digest identifies the registered rule details. Verification describes
the match independently of the reported outcome, so a failed check can be
verified.

- **Unregistered** means the result carries no version or the ledger has no
  registration for that identity and version. An unversioned rule carries no
  version by definition. Rules defined in your own project need a registration
  from your project's CI. A rule sourced only from a local path or file URL
  lacks a publishable identity.
- **Mismatch** means a registration exists for the identity and version, but
  the reported digest differs.

The ledger retains unverified results and checks them again when read. A later
matching registration can make an earlier result verified without republishing
the report. See [Register rule and Rule Set versions](registering-rules.md).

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
