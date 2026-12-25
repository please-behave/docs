# Read the cockpit

The cockpit is the web interface of Please Behave. It shows whether your
repositories are in order, what needs fixing and what the evidence is. You sign
in with your GitHub account and see the repositories that
[GitHub gives you access to](cockpit/access.md).

| Area | Question it answers |
| --- | --- |
| [Overview](#the-overview) | Are we in order, and if not, what needs doing? |
| [Repositories](cockpit/repositories.md) | How is this repository doing, and why? |
| [Policies](cockpit/policies.md) | What is required of whom, from when, and who meets it? |
| [Rules](cockpit/rules.md) | Which rules exist, who uses them and how do they fare? |
| [Evidence](cockpit/evidence.md) | What was run, released and deployed? |

A [statement for a period](cockpit/statement.md) puts the answers for a past
period into one document. The footer links a glossary of every word the cockpit
uses, with a list of what the cockpit does not hold.

## The four states of a repository

Every repository has exactly one state, and all counts, lists and histories use
it. Only [archived repositories](cockpit/repositories.md#find-repositories) have
none.

{{#include cockpit/repository-state.svg}}

| State | Meaning | What to do |
| --- | --- | --- |
| **Exempt** | An administrator set monitoring to Ignored. | Nothing. |
| **To fix** | A requirement is not met, or the latest CI run failed or ended with an error. | Open the repository. The reason is named. |
| **Not checked** | The cockpit cannot tell. | See the reasons below. |
| **In order** | Everything required is met and the latest CI run passed. | Nothing. |

Without a policy nothing is required, and the latest CI run alone decides.

**Not checked** has one of these reasons:

| Reason | What helps |
| --- | --- |
| Never set up | No CI run ever arrived. [Connect the repository](guides/connect-a-repository.md). |
| Latest commit not checked | The newest commit of the default branch has had no CI run for more than an hour, or the time your operator set. See [Nothing arrives from CI](guides/when-something-looks-wrong.md#nothing-arrives-from-ci). |
| Repository list out of date | The server has not heard from GitHub lately. Tell your operator. |
| No commit observed yet | The repository is new or empty. Wait a few minutes after the first commit. |

A new commit that is still waiting for CI does not change the state at once.

## The Overview

The Overview answers these questions for the repositories you chose:

- **Are we in order?** One sentence and three numbers. Each number leads to the
  repositories behind it.
- **What needs fixing?** The repositories in the state To fix, the oldest first.
- **What is nobody checking?** The number for each reason of Not checked.
- **What changed?** Repositories that are newly to fix, back in order, newly
  ignored or new, and waivers that began or ended, since yesterday, 7 or 30 days
  ago.
- **What is most often not met?** The Rule Sets that the most repositories miss.
  One of them often explains a large part of the open work.
- **What is coming up?** The dates of the next 90 days on which a requirement
  starts or a waiver ends, and how many repositories are not ready.
- **Is it getting better?** The states of the repositories and the requirements
  not met, over time.
- **Which organization needs attention?** A comparison, if you see several.
- **Do local checks run before a push?** One sentence that leads to
  [Local checks](cockpit/repositories.md#local-checks).

A repository that is not ready for something within 30 days is marked with a
hint. A hint does not change its state.

## Choose what you see

**Scope.** Narrow the pages to one organization or to **My repositories**, which
are those you can push to. Within one organization, the Overview, the list of
repositories and Local checks can also be narrowed to a **class**, a group that a
policy defines. If you administer no organization and can push to some of the
repositories you see, you start with your own.

**Period.** Histories cover 30, 90 or 400 days up to today. A history begins on
the day the server first recorded it.

**Days.** A day begins and ends in the time zone your operator set for the
installation, UTC if nothing was set. This holds for the dates in policies and
for all histories, so everybody sees the same numbers. Single points in time are
shown in your own time zone.

**Address.** Scope, period, filters and past days are part of the address. Share
the link and the other person sees the same view, limited to the repositories
they may see. **My repositories** then means theirs.

**Go to.** Type the name of a repository, rule or Rule Set into the field in the
header, or a repository and a version such as `shop 2.4.0`. You can also paste
the address of a repository, release or commit on GitHub. A version alone finds
only the latest release of a repository.

**Refresh.** Lists read their data again every five minutes. You can change the
interval, or read at once with **Refresh**. The page of a single run, commit or
release changes only when you load it again. The theme, the interval and the
width of columns are kept in your browser.
