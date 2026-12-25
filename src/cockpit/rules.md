# Rules

This area answers which rules and Rule Sets exist, who uses them and how they
fare. Everybody who can sign in sees all registered rules. Numbers of
repositories include only those you can see.

## The list

For each **Rule Set** you see who requires it, how many repositories use and meet
it, and which of its rules blocks the most of them.

For each **rule** you see how often it ran and failed in the period. Presets
answer the usual questions: which rules **fail most**, **never fail**, **could not
run**, cause the **most local reruns**, are **unverified** or are **not
registered**. A rule that never fails is either well established or checks
nothing.

Rules that a repository keeps for itself are on
[its page](repositories.md#checks).

## Failed or could not run

**Failed** means the rule reached a verdict and the code does not satisfy it.
**Could not run** means that something prevented a verdict, for example a missing
tool, a time limit or an AI model that did not answer. The code may be fine. In
CI both stop the job.

## A Rule Set

The page answers:

- **Is it required?** Which policies require which version, since when, and of
  how many repositories.
- **Who does not meet it?** Each repository with the reason and, where it is
  known, since when. The date is known only if this is the only Rule Set the
  repository misses.
- **Who will not be ready?** For each coming date, the repositories grouped by
  what holds them back.
- **Who uses it?** Each repository with its version, and how the versions spread
  over time.
- **What changed between two versions?** Rules that were added, removed or
  changed since a version you choose.
- **Why does it exist?** The reasons its authors wrote down.

## A rule

Links from CI lead here. The page answers:

- **What does it ask for, and why?** The description, the reasons of its authors,
  the prompt of a review, and the files on GitHub.
- **How do I run it myself?** **Run it locally** names the command, where one
  command is enough.
- **Is it worth it?** How often it failed, and how many failures were found
  before the push.
- **Who runs it?** The repositories, with the version each uses and whether their
  results are verified.
- **Where does it fail?** The repositories, with links to the runs.

To complain about a rule, use **Report a problem**. It opens the issues of the
repository that owns the rule.
