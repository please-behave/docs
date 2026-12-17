# Reports

Reports show how compliance and local checks developed over time. They answer
questions such as how many repositories met their required Rule Sets last
month, how long a failure stayed open, which rules fail most often and for
which commits local hook runs exist. The [ledger](ledger.md) computes them from
recorded history and the [cockpit](cockpit.md) presents them under
**Reports**. See the
[reports contract of the cockpit](https://github.com/please-behave/cockpit/blob/main/why/contracts/browser/reports.md)
and the
[report decision](https://github.com/please-behave/why/blob/main/why/decisions/DEC-0048.yaml).

## Choose a report

Open **Reports** in the header to see the catalog. Each report answers one
question.

| Report | Question |
| --- | --- |
| **Compliance over time** | How did the status of the repositories and the outcomes of their required Rule Sets change from day to day? |
| **Violation duration** | Since when and for how long did required Rule Sets fail, and which failures are still open? |
| **Exemptions** | Which repositories were monitored leniently or ignored, and which required Rule Sets were waived, when, why and by whom? |
| **Point in time** | What applied to a repository at the end of a day, and what was its state then? |
| **Rule effectiveness** | Which rules failed how often at which execution point, and which never failed? |
| **Hook friction** | How many local runs did pushed commits need, and which rules held them up? |
| **Hook coverage** | For which share of the checked commits do local hook runs exist, and where is the gap largest? |

The first three reports build on the history of status, policy outcomes and
monitoring. The last three build on the individual rule results and commits
that the ledger has received. Rule effectiveness shows a time series of one
rule version on request: choose **Show days** in its row.

## Set scope and period

Every report except **Point in time** takes a scope and a period.

- **Scope:** An owner, a repository, a policy or a Rule Set. You choose an
  owner from the owners of the repositories you see, enter a repository with
  suggestions, a policy by its source, path and branch ref and a Rule Set by
  its source, path and ID. For a policy or Rule Set scope, the
  [compliance](#choose-a-report) counts and the lists of violations and
  exemptions cover only that policy or Rule Set. The rule and commit reports
  select repositories only: every rule and commit of those repositories
  counts.
- **Period:** **From** and **To** are calendar dates in UTC and both days are
  included. The default is the 90 days that end today. A period has at most
  400 days and does not end after today. The form reports an invalid entry
  before it reads anything.

**Point in time** takes a repository and a day, by default today.

The form writes scope and period into the address. Bookmark or share the
address to open the same report again; the cockpit reads a report only when
the address holds a complete scope and a valid period.

A report holds a day for the whole UTC day on which it happened. The state of a
day is the state at its end, and a state that held only within a day counts on
no day. All dates in reports appear in full in your locale and without a
distance from today, so that you can compare days with each other.

## See which repositories a report counts

Reports only count what you can see under
[the visibility rules of the cockpit](cockpit.md#control-who-sees-what). Each
result states the scope, the period and **how many repositories in scope you
can see**. The same report can show different numbers to different people. A
scope you cannot see at all, including one that does not exist, shows an empty
report and says so.

## Read days without history

The ledger records history from the release that maintains it. It never
reconstructs the time before. A repository has history from the first moment
the ledger recorded a status for it, and for a repository that was already
known, that is the first event or synchronization after the release.

**Compliance over time** therefore marks these days instead of counting them
as compliant or failing: repositories without a recorded status form the **No
history** series, and a statement names the days on which no repository in
scope has history, tells you when the whole period lies before the history,
and counts the further days on which only some repositories have history.
In **Violation duration** and **Exemptions**, an interval that began with the
history of its repository shows **or earlier** after its start, because it may
have begun before the ledger recorded it. In **Point in time**, a day before the
history states that the history had not begun.

## Read the duration of a violation

**Violation duration** lists failing intervals of required Rule Sets, longest
first. An open violation ends **Open** and lasts until the moment you read the
report. Durations are in whole hours below two days and in whole days
otherwise. The table shows at most 200 entries and the timeline the 25
repositories with the longest violations. When entries are left out, a note
says how many of how many it shows and that the JSON export holds all of them.
Rankings in the rule and commit reports hold at most 100 entries and state how
many exist.

## Understand hook coverage

**Hook coverage** compares the commits that a `check` attestation reported
within the period with the commits to which local hook runs resolve. A commit
counts when the ledger received the first `check` attestation that reports it
within the period, usually from CI. It is covered when a run resolves to it
through the commit links of a push record, as described in
[Link hook runs to a commit](git-hooks.md#link-hook-runs-to-a-commit). The
share is the covered commits per checked commit. The report shows it per day,
and per repository, sender and agent, with the lowest share first.

Coverage measures missing local evidence and never intent. A commit without
linked runs is not a bypass, and the cockpit never calls it one. Known causes
of a gap are:

- The commit was made with a CLI older than push records and commit links.
- The Git hooks were not installed in the clone that made the commit.
- The push record or the runs failed to reach the ledger.
- The platform created the commit, such as a squash or merge commit of a pull
  request, which no local hook saw.
- The push record was truncated and leaves out some of the pushed commits.

**Hook friction** reads the same links for the commits first pushed in the
period. It counts runs per commit with runs and the share of commits that
needed a repeat, and ranks the rules by the runs they did not pass. A pushed
commit without runs counts at no execution point; use hook coverage to find
those.

## Export and print

Each report with a result offers two buttons:

- **Export JSON** saves `report-<report>-<from>-to-<to>.json`, or
  `report-point-in-time-<day>.json`, without another request. The file holds the
  scope, the period, the time of generation, the number of visible repositories,
  the identities that the data refers to and the complete answer of the ledger,
  including the entries that a table leaves out.
- **Print** opens the print dialog of the browser, from which you can also save
  a PDF. The print view leaves out navigation and controls and prints the
  question, scope, period, statements, charts and tables.

Notes, reasons and names in reports come from users and appear escaped.

## Operate the ledger for reports

Reports need nothing beyond the two steps that start the ledger,
`ledger migrate` and then `ledger`, as [Ledger](ledger.md#migrate-the-database-and-start-the-service)
describes.

- **History starts at the release.** The ledger records state intervals and
  monitoring history from the release that maintains them. A repository has no
  history until its first status change or synchronization after the
  rollout, and a platform synchronization covers all inventory repositories
  within one cycle.
- **Backfill runs automatically.** After it starts, the ledger fills the rule
  result aggregates, commit summaries and Rule Set versions seen from the stored
  results and push records in the background. It does not delay readiness or
  ingest, resumes after a restart, runs on one instance at a time and logs its
  progress. Until it completes, rule and commit reports can show lower counts
  for the period before the release. Operators need no further step.
  Results that an instance of an older release stores while a rollout is still
  in progress stay uncounted in the rule aggregates.
- **Storage grows.** The ledger keeps the raw results and the report data and
  has no retention yet, so it deletes nothing. The raw tables grow with the
  number of attestations and results, and the report data is maintained when a
  fact arrives, so reports do not scan the raw rows. Plan the database size
  accordingly.

The ledger requires version 1.26.0 or later for the report reads and the
automatic backfill.

## Publish rule durations

The CLI publishes the elapsed time of each rule result as `duration_ms`, in
milliseconds, with the attestation. The field is optional: a result without it
has an unknown duration. The gateway accepts values from 0 to 86,400,000, from
version 2.4.0, and forwards them unchanged, and the ledger stores them and
aggregates them per rule. The cockpit reports above do not show durations yet.
Durations accumulate from the first release that accepts them, so a report over
them has history only from then on. See [Publish a report](cli.md#publish-a-report).
