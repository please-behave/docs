# Evidence

**What was reported, and what does it show?**

The area has three tabs. They share the
[scope](../cockpit.md#scope-period-and-refresh); search and filters are part of
the address.

## Runs

A **run** is one reported execution of the rules for one commit at one
**checkpoint**: pre-commit, commit-msg, pre-push, CI, release or deploy. Other
pages and this book also call the record an *attestation*. A **variant** tells
apart parallel runs, such as the jobs of a CI matrix.

The list shows the newest runs first, with result, repository, commit and who
reported it. An **agent** named there is self-reported. Filter by result,
checkpoint, variant, reporter or repository. Older runs load as you scroll.

## Releases

Which version did each repository release last, and was it shown to meet the
requirements? The verdict for each release is one of:

| Verdict | Meaning |
| --- | --- |
| **Evidenced in full** | Every Rule Set required on the release day was met for exactly its commit. |
| **Not evidenced in full** | At least one was not. |
| **Not knowable** | The records do not say, for example because no CI run of the commit was reported. |

It states evidence, never whether a release may ship. The tab also shows where
each release is deployed. Filter to one repository or choose a period to see
every release, not only the latest.

## Deployments

What runs on each target now, whether the CI run of the deployed commit passed,
and who reported it.

## The run page

Shows the overall result, whether this run decides a requirement, and every
rule result grouped by Rule Set. Results of the repository's own rules and
results that name no Rule Set are listed apart and count for no requirement.

The cockpit holds the **result** of each rule, **not its output**. The page
links the CI log, or names the terminal where the run happened.

## The release page

Shows the verdict, each Rule Set required on the release day with its outcome,
the next upcoming change, what changed in the requirements since the previous
release, a link to compare the two versions on GitHub and the runs behind it.
If no CI run is recorded for the commit, CI did not run, could not send its
result or reported another commit.

A release approver can use this page as evidence. Approvals are not recorded.

## The commit page

Shows all runs of one commit by checkpoint and every result, so you can compare
what a rule said locally and in CI. **Not reported** means that no run held a
result for the rule, not that it was skipped. It also shows the pushes that
contained the commit and the releases and deployments built from it.

## The trust line

Evidence pages state in one place who reported it, how the sender was
authenticated and how many results are verified:

- **GitHub OIDC:** CI proved which repository's workflow sent it.
- **API key:** the sender named the repository itself; it is not proven.

See [evidence and its limits](../how-it-works.md#evidence-and-its-limits).

## What verified means

A result is **verified** when the files that ran match the registered rule:
identity, version and digest. It does not make the outcome reproducible.
Otherwise it is **unverified** and does not count for a requirement, because the
rule version is not registered or its files were changed. See
[Why a result shows as unverified](../versioning-rules.md#why-a-result-shows-as-unverified).
Registering the version later can make the result count without another run.

A Rule Set is **passed in full** when its used version is registered and every
member that applies to CI has a verified pass. A disabled member still counts.
A review with file triggers is satisfied when its triggers leave it without a
result.
