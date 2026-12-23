# Statement for a period

**What was required, how did it go and what is still open, over a period of
time?**

The statement is one printable document, for example for an audit. Open it with
**Export for a period** on the overview, a repository page or the history of a
policies page. Its address is `/statement`.

## Scope and period

The scope is one repository, or a set chosen by organization, **My
repositories**, a class of a policy or a custom property of GitHub
(`name:value`). Choosing several narrows the set. A single policy or Rule Set
cannot be the scope.

The period has a start and an end date, both included, at most 400 days and not
beyond today. The default is the last 90 days. The head of the document names
scope, period, time of production and the number of repositories.

## Sections

1. **Summary:** the repository states on the first and last day, and the
   direction.
2. **What was required:** policies, classes, Rule Sets and minimum versions.
3. **How it developed:** requirements per day.
4. **What was not met, and for how long:** the longest first, with open ones.
5. **What could not be judged:** repositories that are not checked. For a past
   end date they are only counted.
6. **Exemptions:** waivers and monitoring modes in effect.
7. **Releases:** every release in the period with its verdict.
8. **The rules that ran:** which failed or could not run.
9. **What this statement does not contain.**

Each section defines its terms and says when its history starts, if that is
inside the period. Some sets, for example one without an organization, only
list what was not passed in full in section 4; the statement says so. An
organization with repositories on several code hosts gets no history sections.

Names of people are left out. **Include names** adds them. Repositories archived
today are left out; **Include archived repositories** adds them.

## Print and export

- **Print** opens the print dialog of the browser, from which you can save a
  PDF. Tables are printed in full.
- **Export JSON** saves `statement-<from>-to-<to>.json` with the same data,
  including every day of the charts.

## Limits

Local runs count for no requirement. The output of rules is not held. Which
version of a Rule Set was used on a past day is not recorded. "Verified" is
judged against the rules as registered today. A statement shows only the
repositories its reader can see, so two readers can get different numbers.
