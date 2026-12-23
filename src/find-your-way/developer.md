# Developer or team lead

You build software in one or several repositories, maybe with AI agents writing
code. You want them to meet what is required and to fix what does not.

| Question | Where the answer is |
| --- | --- |
| Is everything of mine fine? | [Overview](../cockpit/overview.md), with the scope [**My repositories**](../cockpit.md#scope-period-and-refresh). |
| Which rule failed, on which commit? | [Repository page](../cockpit/repositories.md#checks), then the [run page](../cockpit/evidence.md#the-run-page). |
| What does the rule ask for, and why? | [Rule page](../cockpit/rules.md#a-rule-page). |
| How do I run the same check locally? | [Running rules](../running-rules.md). |
| Is it a violation, or could the check not run? | [Failed and Could not run](../cockpit/rules.md#the-list). |
| CI is green, so why is my repository To fix? | [Frequent questions](../faq.md#why-is-my-repository-to-fix-although-ci-is-green). |
| Why does a result not count? | [Unverified results](../versioning-rules.md#why-a-result-shows-as-unverified). |
| What will be required, and am I ready? | [Requirements of a repository](../cockpit/repositories.md#requirements). |
| Can I try a new Rule Set before merging it? | [Roll out a policy](../governance-policies.md#roll-out-a-policy), step 2. |
| How do I ask for an exception? | [Request a waiver](../governance-policies.md#request-review-and-retire-a-waiver). |
| Why is my repository lenient or ignored? | [Monitoring modes](../cockpit/repositories.md#monitoring-modes). |
| CI ran, but nothing shows up. Why? | [Diagnose a failed delivery](../cli.md#diagnose-a-failed-delivery). |
| Which commits went out without local checks? | [Local checks](../cockpit/repositories.md#local-checks). |
| Is the commit I release fully evidenced? | [Commit page](../cockpit/evidence.md#the-commit-page). |

## Not answered by Please Behave

- The output of a failing rule is in the CI log or your terminal, not in the
  cockpit.
- Which team is responsible is not recorded; see the repository's CODEOWNERS
  file.

## Your first day

1. [Run the rules](../getting-started.md) in one of your repositories.
2. Install the [Git hooks](../git-hooks.md).
3. Sign in to the cockpit and open your [repository page](../cockpit/repositories.md#the-repository-page).
4. Read **Upcoming requirements** there.
