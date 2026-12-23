# How it works

**How does a result get from a repository to the cockpit, and what can you
conclude from it?**

## How a report reaches the cockpit

{{#include report-flow.svg}}

1. The [CLI](cli.md) runs rules and saves a local report. It can send a summary,
   called an **attestation**, through
   [hook reporting](git-hooks.md#report-hook-runs) or
   [publication from CI](cli.md#publish-a-report). The cockpit calls a reported
   attestation a **run**.
2. The [gateway](gateway.md) authenticates the sender, validates the
   attestation and forwards it to the ledger with the authenticated sender.
3. The [ledger](ledger.md) stores it in PostgreSQL and serves it through its
   read API.
4. The [cockpit](cockpit.md) reads from the ledger. After signing in, you see
   the [reported runs and their rule results](cockpit/evidence.md).

The [GitHub collector](github-collector.md) independently sends the ledger a
list of repositories and the newest commit of each default branch. This lets the
[cockpit](cockpit/overview.md) show repositories that never reported anything.

## What leaves your machine

An attestation carries the report format version, repository identity,
execution point, overall verdict and each result's ID, kind, status and
duration. Where known, it also names the rule, its version and a digest of its
files, the Rule Sets in use, and the commit. A sender can add an agent and a
context, a short label that tells apart parallel runs of one execution point,
such as the jobs of a CI matrix. Set a context only for that purpose.
At `pre-push`, the CLI also sends a
[push record](git-hooks.md#link-hook-runs-to-a-commit) that lists the commits
and references being pushed.

Captured output, messages, findings, explanations and local paths stay in the
local report. See the
[CLI report contract](https://github.com/please-behave/cli/blob/main/why/contracts/report/document.md#publishing-evidence).

## Evidence and its limits

An API key identifies its developer or agent environment by the configured
sender label. Its repository is self-asserted. The agent and context are
self-reported. GitHub OIDC identifies the CI sender by the verified workflow
repository. The verdict is a claim made by the sender. Acceptance confirms that
the ledger stored the submission. Only attestations from the `check` execution
point, which the cockpit calls CI, count toward the state of a repository.
Others, such as `release`, appear in histories and change nothing.

CI platforms without an OIDC adapter can run rules and save local reports. They
cannot send commit evidence, register versions or targets, or record releases or
deployments. See
[DEC-0030, API Keys Serve Agent Environments](https://github.com/please-behave/why/blob/main/why/decisions/DEC-0030.yaml).

Reported runs are an incomplete record. Automatic delivery happens during the
run, with no later retry. See
[DEC-0029, Hook-Bound Execution Points Report Like Any Attestation](https://github.com/please-behave/why/blob/main/why/decisions/DEC-0029.yaml).

Deterministic checks interpret command results and are reproducible. AI reviews
depend on the evidence they receive and can reach different judgments across
runs. A review pass records the judgment for that run and is no proof that the
requirement is satisfied. See
[DEC-0002, Verdicts Carry Their Evidential Weight](https://github.com/please-behave/why/blob/main/why/decisions/DEC-0002.yaml).
