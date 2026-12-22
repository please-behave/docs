# Cockpit

The cockpit shows the reported attestations held by the [ledger](ledger.md).
See the [cockpit repository](https://github.com/please-behave/cockpit) for the
container image and how to start the service from source. Set `COCKPIT_LOG` to
change the log filter, as [Logs](logs.md) describes.

## Configure GitHub sign-in

Serve the cockpit through an HTTPS reverse proxy. Register a GitHub OAuth app
with a callback at your cockpit's HTTPS origin followed by
`/sign-in/callback`, for example
`https://cockpit.example.org/sign-in/callback`.

| Required setting | Value |
| --- | --- |
| `COCKPIT_LEDGER_URL` | HTTP or HTTPS origin of the ledger, such as `https://ledger.example.org`. |
| `COCKPIT_GITHUB_CLIENT_ID` | GitHub OAuth app client ID. |
| `COCKPIT_GITHUB_CLIENT_SECRET` | GitHub OAuth app client secret. |
| `COCKPIT_GITHUB_CALLBACK_URL` | The HTTPS callback URL registered with GitHub. |
| `COCKPIT_COOKIE_KEY` | 64 random bytes encoded as 128 hex digits. Generate it with `openssl rand -hex 64` and use the same key on every instance. |

Set `COCKPIT_BIND_ADDR` if the reverse proxy needs the service to listen on
a different address than the default `127.0.0.1:8080`.

## Control who sees what

GitHub decides who sees what. The [collector](github-collector.md) reads the
collaborators of every repository in its scopes, public ones included, and
the ledger derives access from them. The cockpit has no list of users of its
own. People who only fork a repository and contribute through pull requests
are not collaborators.

- **Sign-in:** You can sign in when you are a collaborator of any monitored
  repository.
- **Private and internal repositories:** You see a repository when you are
  one of its collaborators.
- **Public repositories:** You see a public repository when you are a
  collaborator of it or of any other monitored repository of the same owner.
  A repository whose visibility is unknown counts as not public and is
  visible only to its collaborators.
- **Other owners:** If you have no relationship to an owner, you see nothing
  of it. Dashboard counts, lists, searches, and evidence views only cover
  what you see. Rules and Rule Sets are visible to everyone, but their usage
  only counts repositories you see.
- **Monitoring:** Only an administrator of a repository can
  [change how it is monitored](#set-how-a-repository-is-monitored).

Access changes reach the cockpit with a delay. Revoking or granting
access takes effect after the collector's
[access refresh interval](github-collector.md#configure-the-collector), the
next sync, and the end of your session, which lasts eight hours. Access that
is no longer refreshed stops counting after the ledger's maximum age of 24
hours. Without access data you see nothing. Organization owners and machine
accounts with administrator rights count as administrators, and the effect of
an organization's base permission on private repositories is not verified.

## Navigate the cockpit

The header holds one segment each for the dashboard, **Repositories**,
**Attestations**, **Releases**, **Deployments**, **Rules**, and **Reports**, followed by
the theme toggle and **Sign out**. The current segment is highlighted. On
narrow screens the dashboard segment shrinks to the logo and the other
segments to symbols, and only the current one keeps its name. Every segment
keeps its accessible name, shown as a tooltip on hover and keyboard focus.
**Repositories** stays highlighted on the repository list and on every
repository page.

## Read the repository dashboard

Open `/sign-in` and sign in with a GitHub account that [has access](#control-who-sees-what). The dashboard
shows which repositories need attention, why they need it, and what the
ledger has received recently.

Starting with Cockpit v1.18.0, if you open a cockpit link without an active
session, the cockpit returns you to the requested page after you sign in.
This also applies to rule and commit links in the
[GitHub Job Summary](cli.md#link-the-job-summary-to-the-cockpit).

### Show only your repositories

Starting with Cockpit v1.17.0, the dashboard and the **Repositories** tab share
a switch between **All repositories** (the default) and **My repositories**.
**My repositories** shows repositories where your GitHub account has at least `push` access
(`push`, `maintain`, or `admin`), including access through a team.
The choice is saved only in your browser and applies whenever you use that
browser profile.

On the dashboard, the switch applies to **Repository health**, **Needs
attention**, the **Repository map**, and **Recent activity**. The stale sync
notice still covers the whole overview. On the **Repositories** tab, the
scope combines with the [list filters](#search-and-filter-lists).

When no repository in the overview meets the access minimum, **My
repositories** shows **No repositories of yours**. Select **Show all
repositories** to return to the default scope.
See the [cockpit repository scope requirement](https://github.com/please-behave/cockpit/blob/main/why/requirements/REQ-0062.yaml).

### Repository health

The status tiles count **Failed**, **Warning**, **Unknown**, and **Passed**
repositories in the selected scope. Hover over a tile or focus it with
the keyboard to preview up to three matching names and see how many more
match. Select a tile to filter the **Repository map** by that status. On a
touch screen, a tap on a tile with a preview opens it, and the next tap
applies the filter. The filter is part of the URL, so you can share the
filtered view. Select **Clear status filter** in the map to show every
repository in the selected scope again. The status filter affects only the
map.

The toolbar shows the oldest covering sync completion, marks it when stale,
and reports when no covering sync has completed. Archived repositories are
excluded from the overview.

| State | Meaning | Health |
| --- | --- | --- |
| **Unknown** | No covering sync has completed, the last one is stale, or there is check evidence but no observed head. | Unknown |
| **Never integrated** | A fresh sync covers the repository, and there is no check evidence. | Failed |
| **Current** | The observed head has check evidence for that exact commit. | Passed |
| **Pending** | Check evidence for the observed head is missing within the grace period. | Passed |
| **Overdue** | The grace period has elapsed. | Warning until the final step, then Failed |

For a known state, a **FAIL** or **ERROR** verdict makes the repository's
health **Failed**, and so does a
[policy finding](governance-policies.md#effect-on-repository-health): a Rule
Set that a policy stage in force requires and the repository does not meet.
A waived Rule Set is no finding.
Only attestations that include `check` count toward repository status, commit evidence, and Rule Set completeness. The newest
such attestation supplies the dashboard verdict. Other execution points
appear in attestation histories for information. A repository can show
**Warning** alongside a **PASS** verdict when the passing check was reported
for an earlier commit and the observed head is overdue. The ledger
configures the grace period, overdue steps, and sync staleness.
See the [ledger repository overview contract](https://github.com/please-behave/ledger/blob/main/why/contracts/read/repository-overview.md#heartbeat-and-status).

### Needs attention

**Needs attention** lists failed repositories first, followed by those with
warnings and those with unknown health. Each row links to the repository and
explains why it needs attention. A reported failure or error shows the
verdict, commit, and receipt time. A policy finding shows `Policy:` with the
first unmet Rule Set and its outcome. An overdue repository without a failing
verdict shows the current and total overdue steps. If every repository is
passing, the widget shows how many it checked.

### Repository map

The map shows a chip for each repository. When the overview spans multiple
organizations, the map groups the chips by organization and shows each
group's health counts for the selected scope. A status filter hides groups
with no matches.

Hover over a chip, focus it with the keyboard, or tap it once to preview the
full repository name, health, state, and latest check verdict. **Not
managed** identifies a repository with attestations and no collector inventory
entry. **No evidence** means the ledger has no attestation that includes
`check` for the repository. When there is evidence, the preview shows the
reported commit and receipt time. For a pending or overdue head, it shows
the head commit, how long it has been waiting for evidence, and how many
heads the collector has observed since the last evidence. The count can
miss changes between syncs.

When available, the preview links to the latest recorded release and the
bound versions of completed Rule Sets, and shows the latest deployment
target and receipt time. Follow the chip link to the repository page to see
its latest attestation for each execution-point combination, recent
attestations, releases, and deployments. On a touch screen, tap the chip
again to follow the link. Select an attestation's reported time to see
its rules and outcomes.
See the [cockpit repository overview contract](https://github.com/please-behave/cockpit/blob/main/why/contracts/browser/repository-overview.md).

### Recent activity

**Recent activity** combines up to ten of the newest attestations, releases,
and deployments, ordered by when the ledger received them. Each entry shows
its kind, a link to the repository, the verdict, release version, or deployment
target, and how long ago the ledger received it. If a read fails, the feed
keeps the last entries it received for that kind and identifies the affected
kind.

## Browse repositories

The **Repositories** tab lists the repositories in the
[selected scope](#show-only-your-repositories), one row per repository.
Each row shows the short repository name, its status, the latest
release, and the latest deployment target, each with its relative receipt
time. A dash marks a missing release or deployment. The status is the same
derived state as on the dashboard. Rows are sorted alphabetically by default,
and you can sort by name, status, release time, or deployment time.

Select a name to open the repository page. It shows the monitoring state,
[what policies require](#see-what-a-policy-requires-of-a-repository),
completed Rule Sets, releases, current deployments, the latest attestation for
each execution-point combination, and up to 100 recent attestations. A
repository name that is a verified `github.com/<owner>/<name>` value also
links to GitHub in a new tab. Other values appear as plain text.

When the [collector has reported a CODEOWNERS path](github-collector.md#find-the-codeowners-file)
for a verified GitHub repository, **CODEOWNERS** appears next to the repository
link and opens the file on GitHub in a new tab. The cockpit links to the file
without reading its contents.
See the [cockpit repository page requirement](https://github.com/please-behave/cockpit/blob/main/why/requirements/REQ-0033.yaml).

### Understand Rule Set completeness

Starting with Ledger v1.29.0, a Rule Set bound at `check` is complete when its
bound version is registered and each member that counts has at least one
matching result, all of them [verified](cli.md#how-the-cockpit-verifies-rule-results)
`PASS` results. A member counts if its registered execution points include
`check`, even if it is disabled. A review registered with file change triggers
is satisfied when its triggers leave it without a result. Members from older
registrations without execution point or trigger information still count.

A `PASS` with reason `unregistered` or `mismatch` leaves the Rule Set incomplete.
Starting with Cockpit v1.18.0, the cockpit lists that member as **Unverified**
among the non-passing members and explains the reason. A matching registration
can complete the Rule Set without another run. See
[Why a result shows as unverified](versioning-rules.md#why-a-result-shows-as-unverified).

## Inspect a commit

Every table and detail view that shows a commit together with its repository
links the commit hash to the commit page. The page shows the full commit and
the repository, and groups the attestations reported for that commit by
execution points. Each group links to the attestation detail and lists every
rule result. This includes local hook runs that the sender linked to the
commit after it was created.

With Cockpit v1.14.0 and Ledger v1.23.0, a **Push** section above the
attestations shows each push record that contained the commit, newest first,
up to three. It lists the outgoing commits of a `pre-push` run in push order with
their runs per execution point and how many did not pass, and marks the current
commit. It links the `pre-push` run, or notes that none was reported, and shows
each updated reference with the check at its new tip, or "no check yet". A note
marks a truncated record. The section states which commits a push sent out, not
that the remote accepted them. Without a push record it is absent.

A separate icon next to the hash opens the commit on GitHub in a new tab. The
commit page itself offers only the GitHub link. Both links appear only when
the repository is a verified `github.com/<owner>/<name>` value and the commit
is hexadecimal. Otherwise the hash is plain text.

An attestation that reports no commit and has no linked commit has no commit
page. Its commit cell stays empty, and its detail page still shows the rule
results. A commit without matching attestations shows an empty state.

The commit page has no navigation tab of its own. When you open it from the
Attestations or repository views, that tab stays highlighted, and the return
link follows the browser history, also after a reload. When you open it
directly, the **Attestations** tab is highlighted and the return link leads to
the attestations list.

## Read the context of a run

Every attestation table, that is the **Attestations** tab, the repository page
and the commit page, lists the columns **Reported**, **Commit**, **Repository**,
**Overall**, **Execution point**, **Sender** and **Context**. The repository
page omits **Repository**. An attestation has one execution point, so the
column and the detail fact are singular and show that point. **Context** shows
the label that the sender reported to tell apart parallel runs of one point,
such as `jdk-21` in a matrix, and stays empty for a run without one. The value
is self-reported, like the agent. Runs of one point at one commit appear as
separate rows.

Attestations of the `release` point appear in these tables. Like every point
other than `check`, they are informational and change neither the dashboard,
the verdicts nor the release evidence.

## Read reports

The **Reports** tab opens the catalog of [reports](reports.md): compliance
over time, violation duration, exemptions, point in time, rule effectiveness,
hook friction and hook coverage, each with JSON export and a print view.

## Search and filter lists

The **Repositories**, **Attestations**, **Releases**, **Deployments**, and
**Rules** views share one filter bar. Type to search free text and to see
suggestions for keys, then for values. Confirm a `key:value` token with Enter
or space, or choose a value suggestion, to turn it into a chip. Wrap a value
with spaces in double quotes, as in `target:"Shared environment"`. Each chip
has a remove button. Backspace in an empty input removes the last chip.

Chips with the same key match any of their values (OR). Different keys and
every free-text term must all match (AND). Some keys accept only one value, and
a further value replaces it.

A table cell that belongs to a filter key shows a **Filter by key: value**
button on hover and keyboard focus, and always on touch screens. It adds the
chip to the bar. The **Context** cell adds a `context` chip, for example to
list all runs of one matrix job.

The search text and the chips are part of the address. Copy the URL to share
the filtered view, and use the browser's Back button to undo a chip. The
**Attestations** and **Releases** views apply the filters in the ledger, so
they cover every record and not only the loaded pages. The other views filter
the loaded entries in the browser.

| View | Keys |
| --- | --- |
| **Repositories** | `status` (Current, Pending, Overdue, Never integrated, Unknown), `health` (as on the dashboard), `policy` (`violates`: violates a stage in force, `waived`: waived, no violation, `meets`: meets all), `organization`, `monitoring` (`full`, `lenient`, `ignored`), `archived` (`true` or `false`, one value, preset to `false`), `assignment` and `outcome` (`met`, `failing`, `outdated`, `missing`, `no_evidence`, `waived`; see [Follow policy compliance](#follow-policy-compliance)). Free text searches the repository name. |
| **Attestations** | `overall` (`ERROR`, `FAIL`, `PASS`), `point` (execution point), `context`, `sender` (without the agent), `repository` (one value). Free text searches the repository and sender. |
| **Releases** | `repository`, `sender`, `evidence` (`ERROR`, `FAIL`, `PASS`, `none`). Free text searches repository, version, and sender. |
| **Deployments** | `target` (owner and name), `repository`, `evidence`. Free text searches target, repository, version, commit, and evidence. |
| **Rules** | `kind` (`check`, `review`), `scope` (`set`, `local`). Free text searches rule names and IDs, Rule Set names and IDs, and source or bound repositories. |

## Manage organization policies

The **Organization policies** page lists the [governance policies](governance-policies.md)
bound to an owner. Open it with the **Organization policies** link on a
repository page of that owner. You see it when you can see the owner.

Each binding shows the repository, branch and directory of the policy and
links to its `policy.toml` on the code host. It also shows who bound it and
when, and the state registered last, or that the policy is not registered yet.
The cockpit names a policy state by its commit and registration time, such as
"commit abc1234 registered 2 days ago". The commit is the one that first
registered the content in force, so a later commit that leaves the policy
unchanged does not appear. Below the bindings, the history lists binding
and unbinding events, newest first, with actor and time, and loads older events
on request.

### Follow policy compliance

The **Compliance** section of the page shows how the owner's repositories
[meet the policies](governance-policies.md#evaluate-compliance). For each
bound, registered policy it names the state it evaluates.

The **Assignments** table has one row per assignment of the policy. It shows
the Rule Set, the classes, the stage in force with its minimum version and
date, the number of repositories in scope, and the count per outcome:
**Met**, **Failing**, **Outdated**, **Missing**, **No evidence** and **Waived**. A count
opens the **Repositories** tab filtered by that assignment and outcome. The
row also shows the next announced stage with how many repositories are
**Ready** and **Not ready** for it.

The **Classes** table lists each class with its type and the number of
repositories it selects. It flags a class that selects nothing, and an
attribute class with repositories whose custom properties are unknown, with
their number. That usually means the
[collector lacks a permission](github-collector.md#read-custom-properties).

Only an
[organization administrator](governance-policies.md#organization-administrators)
sees the controls to change bindings:

1. Choose **Bind policy**.
2. Enter the repository, such as `github.com/example-org/governance`, the
   branch and the directory. Use `.` for the repository root.
3. Confirm. The page reloads the bindings and history.

To remove a binding, choose **Unbind** next to it and confirm. If your
administration has lapsed, the cockpit says so and makes no change. It reports
an invalid source and an exhausted binding limit as well.

## See what a policy requires of a repository

The **Policy** section of a repository page lists what the bound policies
require of the repository and what it does not meet yet.

- **Required Rule Sets** has one row for each Rule Set with a minimum in force:
  the minimum version, the day it came into force, the policy source with its
  state, the version the repository binds, and the outcome. A **Failing**
  Rule Set lists its non-passing members, including
  [unverified passes](#understand-rule-set-completeness).
- The announced stages follow in their own table, with the Rule Set, the date,
  the minimum version, and whether the repository is **Ready** or
  **Not ready**.

Within 30 days before a stage takes effect or a waiver expires, the health
explanation on the page hints at it for a repository that is not ready. The hint
is not a finding.

A repository that no policy covers shows that no policy applies. The section
also appears for ignored repositories.

## Set how a repository is monitored

Not every repository fits the default health rules. A repository that only
holds a profile README can look **Never integrated**, and a repository
governed through another repository's pipeline can look **Overdue** because
its own head has no direct evidence. Give such a repository a monitoring mode
and a note that explains the exception. Only administrators of the repository
can change them.

| Mode | Dashboard and health summary | Note |
| --- | --- | --- |
| **Full** | The default. Every health rule applies. | None. |
| **Lenient** | The repository stays on the dashboard. A **Pending** or **Overdue** head is neither counted in the health tiles nor listed in **Needs attention**. A reported **FAIL** or **ERROR** verdict, the **Never integrated** state and policy findings still count. | Required. |
| **Ignored** | The repository appears in no dashboard widget: not in the counts, **Needs attention**, the **Repository map**, or **Recent activity**. | Required. |

A mode never changes the status the ledger derives. The repository page and
the repository list show the same status as for a **Full** repository, such as
**Overdue**. Attestations, releases, and deployments of an ignored repository
keep arriving and stay visible in every evidence view.

### Change the mode

Open the repository page. The **Monitoring** section shows the derived status
and the current mode. For **Lenient** and **Ignored**, it also shows the note,
who set the mode, and when, in your local time with the exact time on demand.
The ledger keeps only the current setting, not a history of changes.

Choose **Full**, **Lenient**, or **Ignored** in the form and select **Save
monitoring**. For **Lenient** and **Ignored**, enter a note of at most 1000
characters. The form reports a missing note next to the field. Choosing
**Full** removes the mode and its note. The page announces success or a
failure, then shows the stored setting. Any viewer signed in to the cockpit
can change the mode.

### Find ignored and archived repositories

The **Repositories** tab includes ignored repositories in the selected scope,
and each one keeps its own page. Archived repositories are hidden by default:
the filter bar starts with the chip **archived: false**. Remove that chip to
list archived repositories too, or filter by **monitoring** to find repositories
with a given mode, as described in [Search and filter lists](#search-and-filter-lists). An archived repository shows an **Archived** chip next to
the heading on its page. The filter is part of the URL.

## View the reported evidence

**Recent activity**, the repository page, and the **Attestations** tab show
each listed attestation's execution point, sender, **Context** when supplied,
and **Agent (as reported)** when supplied. The commit cell links to the [commit page](#inspect-a-commit)
when the attestation has a commit.

The dashboard and **Attestations** tab refresh while the browser tab is
visible. The default interval is five minutes. Use **Refresh interval** to
change it or **Refresh** to read again immediately. A dashboard refresh
keeps the active status filter.

The **Attestations** tab loads older reports as you scroll, and the **Releases**
tab shows [recorded releases](recording-releases.md#view-releases-in-the-cockpit)
with their reported evidence. The
[Deployments tab](recording-deployments.md#view-deployments-in-the-cockpit)
shows what was reported on each target and what evidence is available.
Sessions expire after eight hours.
**Sign out** clears the session in your browser.

See the [cockpit sign-in requirements](https://github.com/please-behave/cockpit/tree/main/why/requirements)
and the [ledger read contracts](https://github.com/please-behave/ledger/tree/main/why/contracts/read).
