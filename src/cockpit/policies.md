# Policies

**What is required of whom, from when, and how much of it is met?**

A [governance policy](../governance-policies.md) makes versions of Rule Sets
mandatory for classes of repositories from a date. A Rule Set is a named,
versioned group of rules. A requirement is one such Rule Set for one
repository.

The **Policies** area lists the organizations you can see. Choose one. Its page
starts with a sentence: how many policies are bound, how many requirements are
not met or waived, and when the next one starts. Without a bound policy, the
repositories are judged by their latest CI run only.

## Required now

One row for each requirement of a policy that is in force: the Rule Set and the
lowest version it needs, the classes, since when, how many repositories meet it
and how many do not.

| Shown | Meaning | What the team does |
| --- | --- | --- |
| **Version too old** | A version below the minimum is used. | Raise the version. |
| **Not passed in full** | The version is sufficient, but a rule failed, is missing or is unverified. | Fix the rule, or see [unverified results](../versioning-rules.md#why-a-result-shows-as-unverified). |
| **Not adopted** | The latest CI run does not use the Rule Set. | [Import it](../external-rule-sets.md). |
| **No CI run** | Nothing to judge. | [Publish from CI](../cli.md#publish-a-report). |
| **Waived** | A waiver excuses it until a date. | Meet it before then. |

Select a number to list exactly those repositories.

## Coming up

Requirements announced for a later date, with how many repositories are
**Ready** and **Not ready**. Ready means the repository would meet it today. An
announced requirement never counts against a repository before its date. Please
Behave does not run a Rule Set against repositories that do not use it, so a
team tries the new version in a pull request first.

## Exemptions

Two kinds exist:

- **Ending:** a [waiver](../governance-policies.md#waivers), declared in the
  policy file with a reason and an end date. To ask for one, propose a change to
  the policy file.
- **Standing:** the [monitoring mode](repositories.md#monitoring-modes) Lenient
  or Ignored, which lasts until someone changes it.

The section lists what is in effect, what ended in the last 90 days and which
declared waivers do not excuse anything yet. **History** below it shows how the
requirements were met over time.

## Policies and classes

Each bound policy is shown with its repository, branch, folder, who bound it and
when, and the state registered last, named by commit and time. A policy that is
**Not registered yet** requires nothing until a CI run of its repository
registers it. Classes show how each selects repositories and warn when a class
matches none, or when properties of some repositories are unknown. Then the
[collector may lack a permission](../github-collector.md#read-custom-properties).
The binding history is folded below.

**Show as of** opens the page for the end of an earlier day, read-only.

## Bind a policy

Only an [organization administrator](../governance-policies.md#organization-administrators)
can bind or unbind.

1. Choose **Bind policy**.
2. Enter the repository name inside the organization, the branch and the folder.
   Use `.` for the repository root.
3. Confirm. The requirements apply once the policy is registered.

To remove one, choose **Unbind**. The dialog first says how many requirements
stop applying. History and earlier statements keep what applied.
