# Auditor

You test whether stated controls existed and worked over a period. The cockpit is
read-only for you, and what you see depends on your
[access on GitHub](../cockpit/access.md).

## Produce evidence for a period

1. **Read [What you can rely on](../evidence.md).** It separates what is proven
   from what is claimed.
2. **Ask for access** to the repositories in scope. A repository that you cannot
   see is missing from your numbers without a notice. The document states how
   many repositories it covers and can list them.
3. **Create the [statement](../cockpit/statement.md)** for your scope and period,
   and save it as PDF and JSON.
4. **Take samples.** Pick releases from the statement and open their
   [pages](../cockpit/evidence.md#a-release). Pick days and look at
   [what applied](../cockpit/repositories.md#look-at-a-past-day).
5. **Read the last section of the statement.** It names what the document does not
   contain.

## Single questions

| Question | Where you find the answer |
| --- | --- |
| What applied to a repository on a day, and was it met? | [Its page as of that day](../cockpit/repositories.md#look-at-a-past-day) |
| What applied to a whole organization on a day? | [Policies as of that day](../cockpit/policies.md#look-at-a-past-day) |
| Which repositories were not in order on a day? | [The list as of that day](../cockpit/repositories.md#look-at-a-past-day) |
| Was version 2.4.0 shown to meet the requirements? | [The page of the release](../cockpit/evidence.md#a-release) |
| Which exceptions existed, with which reason? | [Exemptions](../cockpit/policies.md#exemptions) |
| Who approved an exception? | The pull request in the repository that holds the policy |
| Can records be changed or deleted? | [How long it is kept](../evidence.md#how-long-it-is-kept) |
| Is every repository in the list? | [Which repositories appear](../cockpit/access.md#which-repositories-appear) |

## What you will not find

- The version of a Rule Set that a repository used between two CI runs. The CI run in
  force on a past day names the one it used then.
- Approvals and sign-offs of releases. Look in your ticket or release system.
- The output of rules. It is in the CI log for as long as the CI system keeps it.
