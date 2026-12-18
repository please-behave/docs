# Record releases

`please record release` reports a release to the [gateway](gateway.md) as a
fact: a version and the Git commit it was built from. The command runs no
rules, reads no report and creates no release. It also triggers nothing: the
[ledger](ledger.md) stores the fact and the [cockpit](cockpit.md) shows it.
Record a release after your workflow has published it.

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
    version: v2.2.0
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

The **Releases** tab shows one row per repository with a recorded release.
Each row shows the newest version, when the ledger received it, its evidence
status, and the count of completed Rule Sets when there are any. Repositories
without evidence or with a `FAIL` or `ERROR` outcome appear first. Within
each group, rows are ordered by repository name.

Select the repository name to open its release history, with one row per
release in ledger receipt order, newest first. Hover over the count in
**Completed Rule Sets** or focus it with the keyboard to preview the linked
chips. Select a chip to open the bound version of that Rule Set.

Select a version to open the release detail page. It shows the version, the
full commit, the ledger receipt time, and the sender with its authentication
method.

### What the evidence of a release means

Evidence for a release is reported evidence. The release fact claims nothing
about verification. The ledger looks for the newest attestation with the
`check` execution point for the same repository and commit, and the cockpit
shows the reported outcome and the ledger's evaluation of Rule Set completeness.

- The overall outcome, with a link to the attestation.
- Each Rule Set bound at `check` as **Complete** or **Incomplete**. An
  incomplete Rule Set lists its non-passing members, including any
  [unverified passes](cockpit.md#understand-rule-set-completeness).
- **No evidence** when no such attestation exists. A release is not wrong
  because of that, but nothing was reported for its commit.

A later attestation for the commit or a matching registration can change the
evidence on the next read. See
[Evidence and its limits](overview.md#evidence-and-its-limits).

See the cockpit contracts for the
[releases](https://github.com/please-behave/cockpit/blob/main/why/contracts/browser/latest-releases.md)
and the
[release detail](https://github.com/please-behave/cockpit/blob/main/why/contracts/browser/release-detail.md),
and the ledger's
[commit evidence contract](https://github.com/please-behave/ledger/blob/main/why/contracts/read/commit-evidence.md).
