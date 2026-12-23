# Repositories

**How is each repository doing, and why?**

## Find a repository

The list shows every repository you can see, with its state, the reason, the
time of the latest CI run and its monitoring mode. Switch to the delivery view
for the latest release and deployment. Search by name, or use a preset: **All**,
**To fix**, **Not checked**, **Never set up**, **In order**, **Exempt** or
**Archived**. Archived repositories are hidden otherwise and count nowhere.

## The repository page

The page starts with a verdict: the state and why. Below it, the monitoring mode
is stated. It links to the repository on GitHub and, when one exists, to its
CODEOWNERS file, which the cockpit does not read. Four sections follow.

### Requirements

What must this repository meet? The section names the classes of each policy
that select it and the CI run it is judged on. **Required now** shows each
required Rule Set with the reason, for example *Version too old*, *Not adopted*
or *Not passed in full*, since when, and the policy that requires it. Met ones
are folded. **Upcoming requirements** shows what starts when and whether the
repository is **Ready**. The outcomes are explained in
[Governance policies](../governance-policies.md#outcomes).

### Checks

What is checked here? You see the latest run per checkpoint, such as pre-push
or CI, the ten newest runs, the Rule Sets that passed in full in the latest CI
run and the repository's own rules, which count for no requirement. A failing
local run next to a passing CI run does not change the state.

### Delivery

What shipped? The newest [releases](../recording-releases.md) and what is
[deployed](../recording-deployments.md) on each target.

### History

Since when does it fail, and was it ever fine? A timeline shows the state and
each requirement over the period. A list of monitoring changes says who changed
what, and why. **Export for a period** opens the
[statement](statement.md) for this repository.

## Monitoring modes

Not every repository fits the normal rules, for example one that only holds a
profile page. An administrator of the repository can select
**Change monitoring** on its page.

| Mode | Effect |
| --- | --- |
| **Full** | The default. Every finding counts. |
| **Lenient** | An unchecked latest commit is no finding. Unmet requirements and failed runs still count. |
| **Ignored** | The repository is **Exempt** and the overview does not count it. Its runs stay visible. |

**Lenient** and **Ignored** need a reason. The page shows who set it and when.
For an exception that ends on a date, use a
[waiver](../governance-policies.md#waivers) instead.

## Look at a past day

In **History**, choose **Show as of** to see the repository at the end of an
earlier day (UTC): its state, what was required then, the monitoring mode and
the CI run in force. Checks and delivery are shown for today only. Which version
of a Rule Set was in use on a past day is not recorded.

## Local checks

**Do local checks run before a push, and what do they cost?** Open
**Local checks** from the repository list, the overview or a repository page.

- **Local checks before push:** the share of checked commits that have a local
  run linked to them, over time and per repository.
- **Local reruns:** how often a commit needed another run after one that did not
  pass, and which rules caused this most.
- **By reporter:** for one repository, shown to people who can push to it.

A commit without a linked run is a gap in the record, not proof that someone
skipped a hook. Known causes:

- The command line that made the commit is older than push records.
- The Git hooks were not installed in that clone.
- The push record or the runs did not reach the ledger.
- The platform created the commit, such as a squash or merge commit.
- The push record was truncated.

See [how hook runs are linked to commits](../git-hooks.md#link-hook-runs-to-a-commit).
