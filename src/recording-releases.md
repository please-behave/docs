# Record releases

`please record release` reports a release to the [gateway](gateway.md) as a
fact: a version and the Git commit it was built from. The command runs no
rules, reads no report and creates no release. It also triggers nothing: the
[ledger](ledger.md) stores the fact and the [cockpit](cockpit.md) shows it.
Record a release after your workflow has published it.

You need it when the cockpit should show what was verified for each release.

## Record a release from the CLI

From the checkout root in CI, pass the gateway origin and the version. Set up
[GitHub OIDC](cli.md#authenticate-with-github-oidc) for the job.

```sh
please record release --gateway-url https://gateway.example.org --version 1.4.0
```

- `--version` is an opaque string. It does not have to be a Git tag. The CLI
  sends it exactly as given, including case and whitespace.
- `--commit` names the released commit as a full 40- or 64-digit hexadecimal
  Git object ID. Without it the command uses the commit of `HEAD`. A given
  value need not exist in the local clone.

### Outcomes

| Outcome | Message | Exit code |
| --- | --- | --- |
| Recorded | The release was recorded. | 0 |
| Unchanged | The release is already known with the same commit. | 0 |
| Conflict | The version is already recorded with a different commit. | 2 |

A conflict leaves the recorded release as it is. Recording the same version
with another commit does not replace it, so choose a new version for a new
commit. Invalid arguments, an unresolvable `HEAD`, missing configuration or
credentials, a rejection by the gateway and an unreachable gateway also exit
with code 2. The diagnostics distinguish a gateway rejection from a transport
failure and never contain credentials.

See the [release fact contract](https://github.com/please-behave/cli/blob/main/why/contracts/release-facts/record.md)
and the [gateway ingest contract](https://github.com/please-behave/gateway/blob/main/why/contracts/ingest/release-fact.md).

## Record a release from GitHub Actions

With the [Action and gateway setup](cli.md#publish-from-github-actions), set `release-version`
in the job that publishes the release and grant the job `id-token: write`.
The step runs after the publication and needs no governance run.

```yaml
- uses: please-behave/action@<action-commit-sha>
  with:
    version: v4.6.0
    run: 'false'
    gateway-url: ${{ secrets.PLEASE_GATEWAY_URL }}
    release-version: ${{ github.ref_name }}
```

Replace the Action reference with the full commit SHA of the release you use. Set
`release-commit` to a full Git object ID to record a commit other than `HEAD`.

The job summary shows whether the release was recorded, unchanged or in
conflict. Without a gateway URL the step does nothing and says so. Any other
failure, including a conflict, is a warning unless `publish-required` is
`'true'`, which fails the step. See the
[action publishing guide](https://github.com/please-behave/action/blob/main/docs/publishing.md#recording-a-release).

## Report the release execution point

A `release` execution point, declared as a
[custom point](configuration.md#project-settings), reports an attestation for
the release candidate like any other point. Its attestation is informational and
self-reported, including its context. Evidence, status and release evidence stay
on `check`: a `release` attestation changes none of them. A matrix that runs the
point several times sets a context per run, as shown in
[Publish from GitHub Actions](cli.md#publish-from-github-actions); a single run
sets none.

## View releases in the cockpit

The [Releases tab](cockpit/evidence.md#releases) of **Evidence** shows the
latest release of each repository with the outcome of the CI run of its commit,
whether it was evidenced in full and where it is deployed. Select a release to
open [its page](cockpit/evidence.md#the-release-page). The
[repository page](cockpit/repositories.md#delivery) lists its newest releases.

### What the evidence of a release means

Evidence for a release is reported evidence. The release fact claims nothing
about verification. The ledger looks for the newest attestation with the
`check` execution point for the same repository and commit, and judges which
Rule Sets required on the day of the release were met for that commit. See
[Releases](cockpit/evidence.md#releases) for the verdicts and
[What verified means](cockpit/evidence.md#what-verified-means) for when a Rule
Set is passed in full. A release is not wrong because nothing was reported for
its commit.

A later attestation for the commit or a matching registration can change the
evidence on the next read. See
[Evidence and its limits](how-it-works.md#evidence-and-its-limits).

See the cockpit contracts for the
[releases](https://github.com/please-behave/cockpit/blob/main/why/contracts/browser/latest-releases.md)
and the
[release detail](https://github.com/please-behave/cockpit/blob/main/why/contracts/browser/release-detail.md),
and the ledger's
[commit evidence contract](https://github.com/please-behave/ledger/blob/main/why/contracts/read/commit-evidence.md).
