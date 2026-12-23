# Cockpit

**What does the cockpit answer?** Whether your repositories are in order, what
needs fixing and what shows it.

The cockpit is the web interface of Please Behave. It shows what was reported to
the [ledger](ledger.md). It blocks nothing and decides nothing. You sign in with
your GitHub account and see the repositories GitHub gives you access to
([who sees what](cockpit/operate.md#who-sees-what)).

## The five areas

| Area | Question | What you find |
| --- | --- | --- |
| [Overview](cockpit/overview.md) | Are we in order, and if not, what needs doing? | The number of repositories in each state, what to fix, what changed and what comes up. |
| [Repositories](cockpit/repositories.md) | How is this repository doing, and why? | The list of repositories and one page for each. |
| [Policies](cockpit/policies.md) | What is required of whom, from when? | The requirements of each organization and who meets them. |
| [Rules](cockpit/rules.md) | Which rules exist, who uses them and how do they fare? | Rule Sets, rules, adoption and failures. |
| [Evidence](cockpit/evidence.md) | What was reported? | Runs, releases and deployments. |

For one document that covers a period, for example for an audit, use the
[statement for a period](cockpit/statement.md). Setting up and running the
service is described in [Operate the cockpit](cockpit/operate.md).

The field **Go to** in the header opens the page of a repository, rule, Rule Set
or release tag as you type its name. A release tag is found only among the
latest release of each repository. The footer links the glossary, which lists
each word the cockpit uses next to the word the command line and this book use,
and **Where things moved**, for addresses of the earlier cockpit.

## The four states of a repository

Every repository that is not archived has exactly one state. Counts, lists and
histories all use these states. The first one that applies wins.

| State | Meaning | What to do |
| --- | --- | --- |
| **Exempt** | Monitoring is set to Ignored, on purpose. | Nothing. The reason is shown with the mode. |
| **To fix** | A [requirement](cockpit/policies.md) is not met, or the latest CI run failed or ended with an error. The reason is named. | Open the repository page and fix what it names. |
| **Not checked** | The cockpit cannot tell. | See the reasons below. |
| **In order** | Nothing required is open and the latest CI run did not fail. | Nothing. |

A repository is **Not checked** for one of these reasons:

- **Never set up:** no CI run was ever reported. Add Please Behave to the
  repository and [publish from CI](cli.md#publish-a-report).
- **Latest commit not checked:** the newest commit of the default branch has had
  no CI run for too long. Check that CI ran and could deliver its result.
- **Repository list out of date:** the
  [GitHub collector](github-collector.md) has not synced recently. Ask your
  operator.
- **No commit observed yet:** the collector has not seen a commit.

A repository that is waiting for CI on a very new commit stays **In order**.
Only runs at the CI checkpoint count for a state. Local runs before a commit or
push are shown but change nothing.

A **finding** is a requirement that is not met, or a failed check.

## Scope, period and refresh

**Scope** narrows the pages to some repositories. Choose one organization,
**My repositories** or all of them. **My repositories** are those where you have
at least push access. If you administer no organization and only some of the
repositories you see are yours, you start on **My repositories**. The overview
and the repository list also offer a **class** filter, for the groups of
repositories that a policy defines. The scope is part of the address, so you can
share a link; **My repositories** then shows each reader their own.

**Period** applies to histories: 30, 90 or 400 days, each ending today. Days are
UTC days. A history begins when the ledger first recorded it, and earlier days
are not reconstructed.

**Refresh:** the list views show how old their data is and read again on their
own while the browser tab is visible. The default is every five minutes. Use
**Refresh** to read at once, or change **Refresh interval**. Single pages of a
run, release or commit do not refresh on their own.
