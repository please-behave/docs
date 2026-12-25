# Grant an exemption

An exemption excuses a repository openly, with a reason that everybody can read.

## Choose the kind

| Situation | Take | Who decides |
| --- | --- | --- |
| The repository cannot meet one requirement by the date. | A **waiver** | Whoever approves changes to the policy |
| Many repositories need more time. | A [later date](make-rules-mandatory.md#choose-the-dates) in the policy | The same |
| The repository rarely changes, and it is fine that its latest commit has no CI run. | Monitoring **Lenient** | An administrator of the repository |
| The repository should not be judged at all. | Monitoring **Ignored** | An administrator of the repository |

A waiver covers one Rule Set for one repository and ends on a date. Everything else
still counts. A monitoring mode has no end date and stays until somebody changes it.
Lenient does not excuse a requirement.

## Ask for a waiver

1. Find the file. The page of your repository links the policy that requires the
   Rule Set.
2. Open a pull request that adds this to the file:

   ```toml
   [[waivers]]
   repository = "github.com/example-org/legacy-app"
   rule_set = { source = "github.com/example-org/standards", path = "sets/baseline", id = "baseline" }
   reason = "Replaced by shop and switched off after the migration."
   expires = "2027-05-01"
   ```

   If the Rule Set has a file of its own under `assignments/`, add the waiver there
   and leave out the line `rule_set`.
3. Wait for the approval and the merge.

`expires` is the first day on which the waiver no longer applies. The cockpit shows
the reason to everybody who may see the repository, so write it for them. Date and
reason are required.

If you cannot open a pull request there, ask the owners of the policy.

## Approve a waiver

- Is the reason still true on the last day, and what happens then?
- Is the date realistic? Extending needs another pull request.
- Do several repositories give the same reason? Then the date of the requirement is
  probably wrong.

The waiver takes effect when the merged file has been
[registered](make-rules-mandatory.md#register-the-policy), usually within minutes,
and not before. The page of the repository then says **Waived**. The approval itself
is recorded only in the pull request.

## When it ends

On the last day nothing is sent to anybody. The cockpit says for each waiver whether
the repository is ready for its end, and marks it 30 days ahead. From the date on
the requirement counts again.

- **Extend it** by moving `expires` in a new pull request.
- **End it early** by removing the entry.
- **Remove entries that have ended** now and then. They have no effect, but the
  history keeps them anyway.

## Change the monitoring

An administrator of the repository opens its page and uses
[Change monitoring](../cockpit/repositories.md#change-how-a-repository-is-monitored).
It applies at once and is recorded with name, time and reason.
