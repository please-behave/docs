# Auditor

You test whether stated controls existed and operated over a period. You read;
you do not change anything.

| Question | Where the answer is |
| --- | --- |
| What applied to a repository on a date? | [Look at a past day](../cockpit/repositories.md#look-at-a-past-day). |
| What applied across an organization on a date? | [Policies, **Show as of**](../cockpit/policies.md#policies-and-classes). |
| What happened over the whole period? | [Statement for a period](../cockpit/statement.md). |
| Which violations, and how long did they last? | [Statement, section 4](../cockpit/statement.md#sections). |
| Which exceptions held? | [Statement, section 6](../cockpit/statement.md#sections). |
| What was checked for a release? | [Release page](../cockpit/evidence.md#the-release-page). |
| Who reported it, and how was that proven? | [Trust line](../cockpit/evidence.md#the-trust-line). |
| Does the rule that ran match the registered one? | [What verified means](../cockpit/evidence.md#what-verified-means). |
| Check or AI judgement? | [Evidence and its limits](../how-it-works.md#evidence-and-its-limits). |
| Is every repository in the list? | [GitHub collector](../github-collector.md#configure-the-collector): only the configured scopes. |
| How do I file it? | [Print and export](../cockpit/statement.md#print-and-export). |
| How long is evidence kept? | [The ledger deletes nothing](../cockpit/operate.md#histories-and-retention-in-the-ledger). |

## Not answered by Please Behave

- Which version of a Rule Set a repository used on a past day is not recorded.
- Approvals and sign-offs are not recorded; look in your release or ticket
  system.
- Sign-in needs a GitHub account with access to the repositories.

## Your first day

1. Read [evidence and its limits](../how-it-works.md#evidence-and-its-limits).
2. Ask for [access](../cockpit/operate.md#who-sees-what).
3. Produce a [statement](../cockpit/statement.md) for your period.
4. Sample releases and open each [release page](../cockpit/evidence.md#the-release-page).
