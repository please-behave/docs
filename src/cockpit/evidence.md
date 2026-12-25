# Runs, releases and deployments

The area **Evidence** answers what was reported. Its pages are the source of
everything else in the cockpit.

## Runs

A run is one execution of the rules of a repository. It happened at a
**checkpoint**: `pre-commit`, `commit-msg` or `pre-push` on a developer's machine,
**CI**, or one that the repository defined, such as `release`. A **variant** tells
parallel runs apart, for example those of a build on several systems.

You can filter by result, checkpoint, reporter, repository and period.

The page of a run shows every result, grouped by Rule Set, and says whether this
run decides a requirement. It holds the result of each rule and **not its
output**. For a run from GitHub Actions it links the CI log. Where one command
repeats the run, the page names it.

**Not run** means a rule was due but was left out, for example because another one
failed first. **Not triggered** means that no changed file concerned it, as far
as [the server can tell](../evidence.md#when-a-rule-set-is-passed-in-full).

## Releases

You see the latest release of each repository, its verdict and where it runs.
Choose a repository or a period to see all releases.

### The verdict

| Verdict | Meaning |
| --- | --- |
| **Evidenced in full** | Every Rule Set required on the day of the release was met for exactly its commit, or waived. |
| **Not evidenced in full** | At least one was not. |
| **Not knowable** | The records do not say. Usually no CI run of the commit was reported. |

The verdict is evidence and no approval. It changes when a missing CI run or
registration arrives later. A requirement that started in the course of the
release day counts for the whole day.

### A release

The page of a release shows each requirement of that day with its outcome, what
changed since the previous release, and who reported it. It links the comparison
of the code on GitHub and the runs of the commit.

If the verdict is not what you need, see
[Not evidenced in full: what now?](../find-your-way/release-approver.md#not-evidenced-in-full-what-now)

## Deployments

You see what runs on each target now, whether its CI run passed, and the verdict
for the day of the deployment. This also works for an older version after a
rollback and for a commit without a release. Choose a period to see every
deployment, including those that were replaced since.

Deployments are reported by the workflows that carry them out. The cockpit does
not look at the target itself.

## A commit

The page of a commit shows everything reported for it: the runs at each
checkpoint, every result, the pushes that contained it, and the releases and
deployments made from it. You can compare what a rule said on a developer's
machine and in CI.

**If released today** gives the verdict that a release of this commit would get
now. It names what is missing and the next day on which the requirements change.
Use it before you release.
