# When something looks wrong

Find what you see. Each section says what it means and what to do.

## Nothing arrives from CI

The repository says **Never set up**, or **Latest commit not checked**, although CI
ran. Look at the summary of the CI job.

| What you find | What to do |
| --- | --- |
| The job did not run for the newest commit | Run the workflow. Check whether it skips some paths or branches. |
| A note that no gateway URL is set | The secret `PLEASE_GATEWAY_URL` is missing, or the run belongs to a pull request, which does not send. |
| A warning with a reason, such as `unauthorized` | See [failed deliveries](../cli.md#when-a-delivery-fails). |
| Nothing suspicious | Check that the last step of the workflow ran and has `gateway-url`. |

Then run the workflow again. A result that was not delivered is not sent later by
itself. One that the server [accepted for later](#the-server-cannot-be-reached) is.

## The repository is To fix, but CI is green

CI knows only the rules of the repository. A requirement of your organization is not
met: a Rule Set is missing or too old, or a rule in it did not pass or is
unverified. An advisory review that failed has the same effect. The page of the
repository names the reason, and
[Required now](../cockpit/policies.md#required-now) says what to do for each.

## It is red, and nobody changed anything

Open **History** on the page of the repository and find the day.

- A requirement came into force, or a waiver ended.
- A tool that a rule uses was updated, or a service was not available. Run CI again.
- Somebody ran CI again for an older commit. Run it again for the newest one.
- The latest commit has had no CI run. The state is then **Not checked**.

## A result is unverified

See [What verified means](../evidence.md#what-verified-means). For a shared rule the
owner of the Rule Set has to act, in most cases.

## A repository is missing

- You have no [access](../cockpit/access.md#who-sees-a-repository) to it on GitHub,
  or you got it only hours ago.
- Its organization is not [among those configured](../cockpit/access.md#which-repositories-appear).
- The scope at the top is narrowed, or the repository is archived. **My
  repositories** is empty if you can push to none.
- Everything is missing, also for others. Tell your operator: the server may have
  lost its connection to GitHub.

## Numbers differ between two people

Each person sees only their own repositories. Compare the scope in the address too.

## A push is blocked

Read the output, or `please status --details`. If a rule is wrong, tell its owner
with **Report a problem** on its page. `git push --no-verify` skips the hook. CI still
runs the rule, and the cockpit shows a commit without a local run.

| Message | What to do |
| --- | --- |
| `please` was not found | Install the [command line](../getting-started.md#install-the-command-line). |
| The hooks or imports are not up to date | Run `please sync`. |
| A repository is not trusted | Look at it, then run the `please trust` command from the message. |
| An existing hook is in conflict | See [Git hooks](../cli.md#git-hooks). |

## A rule passes here and fails in CI

- Your copy has files that are not committed.
- The tools have different versions.
- The rule runs only at `check`. Use `please run --at check --checks-only`.

## The server cannot be reached

Rules and hooks work as usual, and a hook only warns. CI passes with a warning unless
`publish-required` is set. Run the CI of the newest commit again when the server is
back.

During an outage of a part of the server, it accepts results and stores them later. The command line then prints `The gateway passes it on to the
ledger later`. There is nothing to do. If such a result is still missing after half
a day, run CI again. To bridge an outage of the whole server, set `retry_seconds` in the
section `[publish]`.

## I have no access, or I cannot change something

[Who sees and may change what](../cockpit/access.md) names who can help.
