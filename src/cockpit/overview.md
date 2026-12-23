# Overview

**Are the repositories in order, and if not, what needs doing?**

The overview counts the repositories in your
[scope](../cockpit.md#scope-period-and-refresh). Archived repositories are left
out. Ignored repositories are only mentioned as a number.

## The verdict and the three states

One sentence sums up the situation, for example how many repositories are to
fix, how long the oldest has been so, how many are not checked and how many are
in order. It also warns when a waiver ends within 30 days and its repository
would not meet the requirement, and when the list of repositories is out of
date.

Below, **In order**, **To fix** and **Not checked** each show a number and how
it compares with a week ago. Select a number to see those repositories. The
[four states](../cockpit.md#the-four-states-of-a-repository) are explained on
the cockpit start page.

## What to work on

**To fix** lists up to ten repositories, the longest open first, each with its
reason. Open the repository to see which rule or
[requirement](policies.md) is behind it.

**Not checked** counts the repositories by reason, for example **Never set up**.
These are gaps: nobody knows whether they are in order. When no repository has
reported anything yet, the page shows the next steps to set one up.

## What changed

This answers what is different from seven days ago. It names the repositories
that are newly to fix, back in order, newly not checked or new. It also lists
what someone decided: repositories newly ignored or no longer ignored, and
waivers added or ended. It needs at least eight days of history.

## Coming up

The dates within the next 90 days on which a requirement starts or a
[waiver](../governance-policies.md#waivers) ends. Each shows how many
repositories are **ready**, which would meet it today, and **not ready**, and
which Rule Sets they miss. Each repository counts only with its next date.

## Trend and totals

The **trend** shows how things developed over the chosen period, in one of two
views:

- **Requirements:** how many required Rule Sets were not met on each day.
- **Repositories:** how many repositories were in order, to fix or not checked.

With more than one organization, a table compares them. With one organization, a
table lists the classes of its policies and how many repositories each selects.

One sentence on **local checks** says for which share of the checked commits
runs before the push exist. Follow it to
[Local checks](repositories.md#local-checks).

**Export for a period** opens the [statement](statement.md) for the same scope.
