# What Please Behave is

Please Behave runs the rules your organization has for its repositories and
shows whether each repository follows them. A rule is a command that must
succeed, or a question that an AI model answers about a change. Rules are files
in Git. They run on a developer's machine and in CI, in the same way for people
and for coding agents.

A web interface, the *cockpit*, collects the results. It answers which
repositories are in order, what is missing in the others, what becomes mandatory
soon and what applied on a past day.

## What you get

- **Developers** learn before a push what CI would reject, with one command and
  the same rules.
- **Those who set the rules** decide which rules are mandatory, for which
  repositories and from when, and see who is ready before the date.
- **Those who have to show it** can look up a release, a past day or a whole
  period, and see what was recorded and how far it can be trusted.

{{#include result-path.svg}}

A repository can start with the command line alone. The cockpit, mandatory rules
and everything that looks across repositories need a server that your
organization runs: four containers and a PostgreSQL database. This book calls
whoever runs it your *operator*.

## What it does not do

- **It blocks nothing from outside.** A commit, push or CI job stops only when a
  rule of the repository itself fails. The cockpit and the policies of an
  organization inform people. They stop no release and no deployment.
- **It does not repair code**, and it is no CI system: CI starts it.
- **It does not prove that software is good.** In order means that the required
  rules passed. An AI review can be wrong.
- **It does not know your teams, approvals, test reports or coverage.**
- **It sends no notifications**, neither by mail nor by chat. You look, or you
  let CI tell you.
- **It does not run in a sandbox.** Rules are programs that run with the rights
  of the person or CI job that starts them.

## What it depends on

The cockpit depends on **GitHub**: its list of repositories, the sign-in and the
rights of each person come from there, and only results from GitHub Actions
count for mandatory rules.

| Works without GitHub and without a server | Needs GitHub and a server |
| --- | --- |
| Checks, AI reviews, Git hooks, local reports | The cockpit |
| Sharing rules through any Git host | Mandatory rules for an organization |
| | Results of CI, releases and deployments |

The command line runs on macOS and Linux, on Apple or Intel and on x64 or ARM64
processors. There is no Windows build. The downloads come with checksums but are
not signed or notarized.

## Choose your way in

| You want to | Start here |
| --- | --- |
| try it on your own machine | [Get started](getting-started.md) |
| decide what is mandatory, for whom and from when | [Governance owner](find-your-way/governance-owner.md) |
| get a repository in order and keep it there | [Developer](find-your-way/developer.md) |
| watch several repositories and prepare for dates | [Team lead](find-your-way/team-lead.md) |
| write rules and share them | [Rule author](find-your-way/rule-author.md) |
| show what applied and what happened | [Auditor](find-your-way/auditor.md) |
| judge whether a version meets what is required | [Release approver](find-your-way/release-approver.md) |
| run the server | [Platform repository](https://github.com/please-behave/platform) |

This book describes the newest [platform version](https://github.com/please-behave/platform/blob/main/docs/versions.md).
Where something changed, a note in that section says so, for example "From platform 1.1.0".

## License and commercial use

Please Behave is source-available under the [PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/).

**Free to use** for any noncommercial purpose. This includes personal projects, study and research without an intended commercial application, and use by charitable organizations, educational institutions, public research organizations, public safety and health organizations, environmental protection organizations and government institutions, however they are funded.

**Not covered** is use for commercial purposes. We understand this to include internal use in a for-profit company, even if Please Behave is never sold or shown to customers.

**Want to use it commercially?** That is possible under a separate agreement. Please [get in touch](https://github.com/please-behave/docs/issues/new) before you start.

This is a summary. Only the license text is binding.
