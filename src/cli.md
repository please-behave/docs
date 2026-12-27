# Command line

The program `please` runs the rules of a repository. This page lists its commands,
what they return and how they behave. `please help` and `please <command> --help`
show the options of your version.

Run every command in the root of the Git repository.

## Commands

| Command | What it does |
| --- | --- |
| `please init` | Creates `.please/` with examples. Stops if the directory exists. |
| `please sync` | Checks all files in `.please/`, fetches imports and installs, updates or removes the Git hooks. |
| `please trust <repository>` | Allows imports from a repository on this machine. `--list` shows them, `--remove` takes one back. |
| `please run` | Runs the rules of a checkpoint and saves a report. |
| `please status` | Shows a saved report without running anything. |
| `please publish` | Sends the newest report to the server. |
| `please register` | Sends versions of rules and Rule Sets, targets and policies. `--dry-run` only checks them. |
| `please record release` | Reports which commit a version was built from. |
| `please record deployment` | Reports what was deployed to a target. |

`--no-color` works with every command, as does the variable `NO_COLOR`.

### Options of `please sync`

`--yes` installs hooks without asking. It is required where no terminal is attached,
such as in CI. It never grants trust.

### Options of `please run`

| Option | Meaning |
| --- | --- |
| `--at <point>` | The checkpoint. Default: `pre-push`. |
| `--checks-only` | Runs checks and leaves AI reviews out. They are reported as `NOT_RUN`, and the result speaks only for the checks. |
| `--plan` | Shows what would run and with which input. Runs nothing and saves nothing. |
| `--json` | Prints the plan as [JSON](https://github.com/please-behave/cli/blob/main/why/contracts/plan/preview.md). |
| `--fail-fast` | Starts nothing more after the first failure that blocks. |
| `--max-parallel <n>` | How many checks run at the same time. |
| `--progress <style>` | `auto`, `plain` or `tty`. |

### Options of `please status`

`--details` adds findings and the output of the rules. `--report <number>` shows an
older report.

### Options for the server

| Command | Options |
| --- | --- |
| `please publish` | `--gateway-url`, or the variable `PLEASE_GATEWAY_URL` |
| `please register` | `--gateway-url`, not needed with `--dry-run` |
| `please record release` | `--gateway-url`, `--version`, and `--commit` if it is not the current one |
| `please record deployment` | `--gateway-url`, `--target`, `--repository`, and either `--version` or `--commit` |

Sending with these commands works only in GitHub Actions, in a job with
`id-token: write`. Commits are given with their full ID.

## Results

| Result | Meaning | Stops the run from passing |
| --- | --- | --- |
| `PASS` | The expectation holds. | |
| `FAIL` | The rule found a violation. | Yes, except for an advisory review |
| `ERROR` | The rule reached no verdict. | Yes, except for an advisory review |
| `NOT_RUN` | The rule was due but not started, for example after a failed prerequisite. | The cause does |
| `CANCELLED` | The rule was stopped while it ran. | Yes |

Checks run first and at the same time. Reviews follow only if all checks passed.
A checkpoint without rules passes.

## Exit codes

| Code | Meaning |
| --- | --- |
| 0 | Success. For `please run`: all required rules passed. |
| 1 | A rule failed, `please status` found a report that is out of date, or `please register` found invalid content in a file. |
| 2 | An error: a wrong file or option, a rule that could not run, a missing trust or confirmation, a failed delivery. |
| 3 | `please status` was asked for a report that does not exist. |

For a report that is up to date, `please status` returns the code of its run.

## Reports

Each run saves `.please/reports/<number>.json`. The newest ten are kept, unless you
[change the number](configuration.md#project-settings). A report holds the output of
the rules without removing secrets, so Git ignores the directory.

`please status` compares the report with your files:

| Word | Meaning |
| --- | --- |
| `CURRENT` | Nothing changed since the run. |
| `STALE` | Files or the commit changed. |
| `UNKNOWN` | The comparison is not possible, because some files could not be read completely. |

`please publish` sends only a report that is `CURRENT`.

## Variables

| Variable | Meaning |
| --- | --- |
| `PLEASE_GATEWAY_URL` | Address of the server for results |
| `PLEASE_GATEWAY_KEY` | Key for results from Git hooks |
| `PLEASE_AGENT` | Name of the coding agent, shown in the cockpit as claimed. At most 256 characters. |
| `PLEASE_CONTEXT` | Variant, to tell parallel runs apart. At most 128 characters. |
| `PLEASE_CHANGE_BASE` | Commit with which reviews at `check` compare. The GitHub Action sets it. |

Rules and adapters see none of the variables that begin with `PLEASE_`.

## Git hooks

`please sync` installs only the hooks that your rules need: `pre-commit`,
`commit-msg` and `pre-push`. Do not copy them between clones.

- **An existing hook** is kept if it is an executable `#!/bin/sh` script. The part
  of Please Behave goes to its beginning, between two marked lines. In any other case
  `please sync` stops and changes nothing. Turn the hook into such a script, or call
  `please run --at <point>` from your own tool.
- **`core.hooksPath`** is respected if it points into the working tree.
- **A hook looks at your files as they are**, not at what is staged or pushed.
- **A hook never changes anything itself.** If hooks or imports are out of date, it
  stops and asks for `please sync`.

A hook also stops Git if `please` is not on the `PATH`.

If hooks [send results](guides/connect-a-repository.md#send-local-results-too), three
more hooks note which run belongs to which commit. This stays right after an amend, a
rebase or a squash on your machine. It is lost after a cherry-pick, or a squash or
rebase merge on GitHub. At the push one report names the commits that go out, 100 at
most. Each delivery waits at most 30 seconds.
[`publish.retry_seconds`](configuration.md#publish) repeats what the server did not take.

## When a delivery fails

The message ends with a reason and, if the server answered, with an ID:

```text
... (reason=invalid_document request_id=<uuid>)
```

| Reason | Meaning and next step |
| --- | --- |
| `gateway_unreachable` | No answer. Check the address, the network and the proxy. |
| `unauthorized` | The key is wrong, or the server does not accept this repository. Ask your operator to allow it, and check that the address is exactly the one you were given. |
| `oidc_required` | A key was used where only GitHub Actions is accepted. |
| `execution_point_not_allowed` | With a key, only results of `pre-commit`, `commit-msg` and `pre-push` can be sent. |
| `repository_mismatch`, `source_mismatch` | The repository named is not the one the workflow runs in. Check `origin` and `repository` under `[publish]`. |
| `invalid_json`, `invalid_document` | The server does not understand the content. Update the command line. |
| `release_conflict`, `target_unregistered` | See [When recording fails](guides/record-releases-and-deployments.md#when-recording-fails). |
| `body_too_large` | The report is too large. Ask your operator for the limit. |
| `rate_limited` | Too many deliveries. Try again later. |
| `request_timeout` | It took too long. Run it again. |
| `invalid_receipt`, `gateway_rejected`, `gateway_error` | An unexpected answer. Try again, then ask your operator. |
| anything else | A problem inside the server. Give the ID to your operator. |

A message without a reason describes a problem on your side, before anything was
sent, such as a missing `id-token: write`.

## The GitHub Action

[`please-behave/action`](https://github.com/please-behave/action#inputs) installs the
command line, runs it and sends the result. It works on the runners of GitHub for
Ubuntu 24.04 and macOS 15, on x64 and ARM64. Its page lists all inputs. The ones used
in this book are:

| Input | Default | Meaning |
| --- | --- | --- |
| `version` | none | Version of the command line to install |
| `install` | `'true'` | `'false'` uses the one that is already there |
| `sync` | `'false'` | Runs `please sync --yes` first, needed for imports |
| `run` | `'true'` | `'false'` runs no rules |
| `execution-point` | `check` | The checkpoint to run |
| `checks-only` | `'false'` | Leaves out AI reviews |
| `gateway-url` | none | Sends the result to this address |
| `publish-required` | `'false'` | Makes a failed delivery fail the step |
| `register` | `'false'` | Registers versions, targets and policies. A failure always fails the step. |
| `release-version` | none | Records a release |
| `deployment-target`, `deployment-repository`, `deployment-version`, `deployment-commit` | none | Record a deployment |
| `context` | none | Names the variant of a parallel run |
| `cockpit-links` | `'false'` | Links the summary to the cockpit |

On other CI systems you can install the command line yourself and run the rules. Their
results cannot be sent, because the server accepts results of CI only from GitHub
Actions.
