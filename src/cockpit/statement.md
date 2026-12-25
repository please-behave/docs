# Statement for a period

The statement is one document that says what was required over a period, how it
went and what is still open. It is made for filing, for example for an audit or a
report to management.

## Create it

1. Open **Statement for a period**. The Overview, the page of a repository, the
   page of an organization's policies and the area Evidence link to it.
2. Choose the repositories: a single one, or a set by organization, **My
   repositories**, a class of a policy or a property on GitHub. Several choices
   narrow the set together. A single policy or Rule Set cannot be chosen.
3. Choose the first and the last day. The period covers at most 400 days.
4. Decide on two options. Names of people are left out unless you choose
   **Include names**. Repositories that are archived today are left out unless you
   choose **Include archived repositories**.
5. **Print** it, also into a PDF, or **Export JSON** to process the same data.

## What it contains

- the states of the repositories on the first and the last day
- what was required, by which policy
- how it developed day by day
- what was not met, and for how long
- what could not be judged
- the exemptions in effect, with their reasons
- every release and every deployment with its verdict
- the rules that ran and failed
- what the statement does not contain

The head names the scope, the period, the time zone, the time of production and
the number of repositories.

## Before you file it

- **It shows what its reader may see.** Two people can get different numbers for
  the same period. State whose access was used.
- **It uses the repositories, names and registered rules of today**, also for a
  past day.
- **If you choose no organization and no single repository**, the section on what
  was not met leaves out Rule Sets that were missing or too old, and gaps without
  a CI run.
- **A history may begin inside the period.** The section then names the day.
- **Local runs count for nothing** in it, and the output of rules is not held.
