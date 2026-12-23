# Rules

**Which Rule Sets and rules exist, who uses them and how do they fare?**

Everyone who is signed in sees all registered rules. Numbers about repositories
only count the ones you can see.

## The list

A sentence says how many rules and Rule Sets are registered, and how many rules
failed, never failed or could not run in the period.

- **Rule Sets:** which policies require each, how many repositories use it, how
  many meet it and which member rule blocks the most.
- **Rules:** kind, owner, Rule Sets, runs, failures, rate and local reruns.

A rule is either a **check**, which runs a command and is deterministic, or a
**review**, in which an AI model judges. Presets answer common questions, such
as **Fail most**, **Never fail**, **Could not run**, **Cause most local
reruns**, **Unverified** and **Not registered**. Rules that a repository defines
for itself and that belong to no Rule Set appear on
[its page](repositories.md#checks) instead.

**Failed** means the code did not satisfy the rule. **Could not run** means a
problem prevented a verdict; it is not a violation.

## A Rule Set page

**Is it required, who uses which version, and who lags behind?** The page says
since when which version is required and how many repositories meet it, then:

- **Adoption by version:** repositories per version, how many pass it in full
  and which rule blocks them.
- **Who lags:** repositories with a version too old or that have not adopted it,
  at most ten listed. No date is shown for how long.
- **Required by:** the policies, classes and dates.
- **Rules in this version:** the members, their failures and how many
  repositories each holds back now.
- **Repositories:** every user, its version and whether it passed in full.
- **Met over time** and **Versions in use:** the development over the period.

It also shows why the Rule Set exists, and its other versions.

## A rule page

**What does this rule do to the repositories that run it?** CI logs link
here. The page shows, in this order:

1. What the rule is: kind, repository, path, version, commit and digest.
2. A sentence on the period: how often it ran and failed, and how many failures
   were caught before the push.
3. **Effectiveness:** the numbers per checkpoint and per day.
4. **Where it fails:** the repositories, with links to the failing runs.
5. **Why this rule exists:** the reasons its authors registered, if any.
6. **Definition:** which Rule Sets use it, the owner, the review prompt and the
   registered files.

The output of a rule is not held; read it in the
[CI log or terminal](evidence.md#the-run-page). To fix a failing rule, see
[Running rules](../running-rules.md). To add or change one, see
[Register rule and Rule Set versions](../registering-rules.md).
