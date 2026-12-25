# Repositories

This area answers how one repository is doing and why, today and on a past day.

## Find repositories

The list shows each repository with its state, the reason and its latest CI run.
Presets answer the usual questions, for example **To fix**, **Never set up**,
**Waived** or **Nothing required**. The last one holds the repositories of which
no policy requires anything, now or later.

Switch to **Delivery** to see what each repository released and deployed last.
**Latest commit, if released** says there how many required Rule Sets the newest
commit meets today.

Archived repositories are left out of all counts. The preset **Archived** lists
them.

## The page of a repository

The first sentence gives the state and its reason. The page then answers which
classes the repository belongs to, which CI run it is judged on, and what follows
from it.

### Requirements

*What must this repository meet?* Each required Rule Set is listed as not met,
waived or met, with the reason and since when. The
[outcomes](policies.md#required-now) are explained with the policies.

**Upcoming** shows what starts later and whether the repository is **Ready**. If
it is not, the page names what is missing. Within 30 days of the date it says
**At risk**.

### Checks

*What is checked here?* You see the latest run for each checkpoint, the latest
runs, and the repository's own rules. These belong to no shared Rule Set and
count for no requirement. When they fail in CI, the CI run fails, and that does
count. A failing local run changes nothing.

### Delivery

*What was shipped?* The latest releases and what is deployed where.

### History

*Since when is it failing, and was it ever fine?* A time line shows the state,
each requirement and the dates on which requirements started. Changes of the
monitoring mode are listed with who made them and why.

## Change how a repository is monitored

An administrator of the repository can choose **Change monitoring** on its page.

| Mode | Effect |
| --- | --- |
| **Full** | Everything counts. This is the default. |
| **Lenient** | A latest commit without a CI run is no problem. Failed runs and unmet requirements still count. |
| **Ignored** | The repository is **Exempt** and left out of the Overview. Its runs stay visible. |

Lenient and Ignored need a reason. They have no end date, so they stay until
somebody changes them. [Grant an exemption](../guides/grant-an-exemption.md)
helps to choose between a mode and a waiver.

## Look at a past day

- **One repository:** choose **Show as of** in its history. The page shows the
  state, the requirements, the monitoring mode and the CI run in force at the end
  of that day. Checks and Delivery are shown for today only.
- **All repositories:** select a day in the chart *Repositories by state* on the
  Overview. The list shows the state of each repository on that day and today.

To learn which version of a Rule Set the repository used on that day, open the CI run
that the page names. What it used between two CI runs is not known.

## Local checks

This page answers whether rules run before a push and how often they have to run
again. The list of repositories and the Overview link to it.

- **Local checks before push** is the share of commits checked in CI that also
  have a local run.
- **Local reruns** counts further local runs of a commit after one that did not
  pass, and names the rules that caused most of them.
- For a single repository, people who can push to it also see the numbers by
  reporter.

A commit without a local run is a gap and no proof that somebody skipped a hook.
Known causes are:

- the clone has no hooks installed, or an old command line
- the hooks do not send their results
- the delivery failed
- the commit was made on GitHub, such as a squash or merge commit
- the push held more commits than one report can list
