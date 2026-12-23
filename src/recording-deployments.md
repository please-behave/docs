# Record deployments

After your workflow deploys software, use `please record deployment` to report
which version or commit went to a target. A repository such as
`github.com/example/infra` can own the target and report the deployment of
software from `github.com/example/app`. The command only sends a fact.

You need it when you want to see what runs where.

## Declare and register a target

In the repository that manages the target, add a top-level entry to
`.please/config.toml`. If the file already has `targets = []`, remove that line
when adding your first entry.

```toml
[[targets]]
name = "production"
description = "Production environment"
```

The description is optional. Target names are case-sensitive and unique within
an owner. Start the name with an ASCII letter or digit. You can use letters,
digits, dots, underscores and hyphens after that.

From the owner's checkout root in CI, run the following command with
[GitHub OIDC](cli.md#authenticate-with-github-oidc).

```sh
please register --gateway-url https://gateway.example.org
```

The CLI validates target declarations before sending any batches. It sends
targets after any rule and Rule Set batches and reports `created` or
`unchanged` for each target. Both are successful outcomes. Re-registering
the same target keeps its original description. You can register targets on
their own. With GitHub Actions, use the same
[`register: 'true'` input](registering-rules.md#register-from-github-actions).

The gateway assigns ownership to the verified workflow repository in
lowercase. Report deployments to the target from that repository.
See the CLI's [project configuration contract](https://github.com/please-behave/cli/blob/main/why/contracts/configuration/project.md#deployment-targets),
its [registration contract](https://github.com/please-behave/cli/blob/main/why/contracts/release-facts/registration.md#deployment-targets)
and the [ledger registration contract](https://github.com/please-behave/ledger/blob/main/why/contracts/ingest/target-registration.md).

## Report a deployment from the CLI

From the reporting repository's checkout root, pass the name of a registered
target owned by the authenticated sender and explicitly name the deployed
repository. Use the same [GitHub OIDC setup](cli.md#authenticate-with-github-oidc)
as for registration.

```sh
please record deployment --gateway-url https://gateway.example.org \
  --target production --repository github.com/example/app --version 1.4.0
```

You can pass a normalized repository identity or a network Git URL. Pass
exactly one of `--version` and `--commit`. A version is sent as supplied and can
be reported before a matching [release](recording-releases.md) is recorded.
Use `--commit` with a full 40- or 64-digit hexadecimal Git object ID to report
a commit directly.

| Outcome | Meaning | Exit code |
| --- | --- | --- |
| Recorded | The ledger accepted a new current deployment for this target and repository. | 0 |
| Unchanged | The current deployment already reports the same version or the same explicit commit. | 0 |
| Unknown target | The target name is unregistered for this authenticated sender. | 2 |

Reporting an earlier version or commit again after a different deployment
records a new event. Invalid arguments, missing credentials or configuration,
gateway rejection and delivery failures also exit with code 2. See the
[CLI deployment command contract](https://github.com/please-behave/cli/blob/main/why/contracts/release-facts/deployment.md)
and the [gateway deployment ingest contract](https://github.com/please-behave/gateway/blob/main/why/contracts/ingest/deployment-fact.md).

## Report a deployment from GitHub Actions

Use the [Action and gateway setup](cli.md#publish-from-github-actions).
Grant the job `id-token: write` and add a step after it deploys the software.
A step with `run: 'false'` can report a deployment on its own.

```yaml
- uses: please-behave/action@<action-commit-sha>
  with:
    version: v4.6.0
    run: 'false'
    gateway-url: ${{ secrets.PLEASE_GATEWAY_URL }}
    deployment-target: production
    deployment-repository: github.com/example/app
    deployment-version: '1.4.0'
```

Replace the Action reference with the full commit SHA of the release you use.
Supply the version your workflow deployed, or replace `deployment-version`
with `deployment-commit` and pass the full Git object ID.

With valid inputs, a missing gateway URL skips delivery and adds a notice to
the job summary. The summary reports recorded, unchanged or unknown target
even with `summary: 'false'`. Delivery failures, including unknown targets,
produce a warning by default. Set `publish-required: 'true'` to fail the step
on a delivery failure. Missing required deployment inputs or supplying both a
version and a commit fails the step regardless of that setting. See the
[Action publishing guide](https://github.com/please-behave/action/blob/main/docs/publishing.md#recording-a-deployment).

## View deployments in the cockpit

The [Deployments tab](cockpit/evidence.md#deployments) of **Evidence** shows
what runs on each target now: the release or commit, the outcome of its CI run,
who reported it and, for the latest release of a repository, whether that
release was evidenced in full. You can group by target or repository. The
[repository page](cockpit/repositories.md#delivery) shows where a repository is
deployed. See the
[cockpit deployments contract](https://github.com/please-behave/cockpit/blob/main/why/contracts/browser/deployments.md).

### What the evidence states mean

| State | Meaning |
| --- | --- |
| Passed, failed or error | The result of the newest CI run for the deployed repository and commit. |
| Not recorded | The commit is known, but no CI run is recorded for it in that repository. |
| Commit unknown | The reported version has no matching release fact yet, so it cannot be resolved to a commit. |

Rule Sets count only
[verified results](cockpit/evidence.md#what-verified-means), as for other commit
evidence. The reported outcome can be `PASS` while an unverified member leaves
its Rule Set incomplete.

A later attestation, matching release or matching rule registration can change
the evidence on the next read. A deployment is reported evidence from the
sender. Its receipt time tells you when the ledger received the report. See
[Evidence and its limits](how-it-works.md#evidence-and-its-limits) and the
[ledger deployments contract](https://github.com/please-behave/ledger/blob/main/why/contracts/read/deployments.md).
