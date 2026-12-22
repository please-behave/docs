# Git hooks

Git hooks are optional. The `pre-commit`, `commit-msg` and `pre-push`
verification hooks each run the execution point of the same name. The
`post-commit`, `post-merge` and `post-rewrite` hooks only keep
[commit links](#link-hook-runs-to-a-commit) up to date; nothing is sent before a push.
Run the `check` point and custom points directly, for example in CI.

## Install and update hooks

You never write hooks yourself. `please sync` derives the hooks you need from
your enabled Rule assignments, including those inherited from Rule Sets and
imports, and installs, updates or removes them. Run it after every change to
`.please/`. Verification hook failures block Git, including a `please` that
is missing from `PATH`.

Synchronization follows these steps: validate the configuration, inspect the
current state, plan the changes, ask for confirmation, apply and verify. A
synchronized state needs no prompt and no write. Changes are displayed and need
confirmation in a terminal. If you decline, no terminal is available, a conflict
exists or a step fails, the command exits with code 2 and keeps the previous
report. `please run` for a Git hook point performs the same reconciliation
before it runs any Rule, and inside a hook it is read-only: drift fails with
the instruction to run `please sync`. `--plan` never synchronizes.

For unattended setup, `--yes` approves the displayed plan without a terminal.
It manages declared integration state only and does nothing when everything is
synchronized.

```sh
please sync --yes
```

Importing Rule Sets from a Git repository additionally requires
`please trust REPOSITORY`; `--yes` never grants trust.

## Hook input

A hook does not pass its arguments to your checks, and standard input is
empty. Staged files, the commit message and the pushed references are in the
[run context](configuration.md#rule-inputs). Checks of `commit-msg` find the
message file there; see
[Review commit messages](configuration.md#review-commit-messages) for a
complete example.

A check must not run Please Behave again in the same repository. A guard blocks
nested runs and synchronization before anything is written. Checks may run
Please Behave in other repositories.

## Report hook runs

When a hook's execution point is listed in
[`publish.run_at`](configuration.md#publish-settings), the hook's `please run`
attempts to send an attestation from that run before it exits, even if the run
fails. A CLI that supports commit links generates a UUID for each verification
hook run and includes it as `run_id` in the attestation. The CLI omits the
commit at `pre-commit` and `commit-msg` because Git is still creating it. At
`pre-push` it uses the commit saved in the report.

Set `PLEASE_GATEWAY_URL` to the [gateway origin](cli.md#configure-publication)
and `PLEASE_GATEWAY_KEY` to the bearer key issued by the gateway operator in
the environment that runs Git. The key variable name is fixed, and the CLI
keeps it out of check and adapter processes. A missing gateway origin or key,
a rejected request, or an unreachable gateway produces a warning and leaves
the run's exit status unchanged. Each delivery request has a 30-second
timeout; CLI v4.4.0 and earlier allow three seconds.

## Link hook runs to a commit

With CLI v4.3.0 or later, `please sync` installs the reporting hooks
`post-commit`, `post-merge` and `post-rewrite`, and a reporting section in
`pre-push`, when `publish.run_at` includes `pre-commit` or `commit-msg`. The
reporting hooks never block Git: a failure produces a warning. They never
contact the network, and nothing is sent when you commit, merge or rewrite.

Each verification run keeps its ID pending, together with the commit that was
`HEAD` when it ran, in the current worktree's Git metadata. The CLI keeps up to
100 pending runs. The assignments below live in the clone's common Git
directory, for the 1,000 most recently assigned commits, and survive a push.
Nothing is written to the commit, the commit message or the working tree.

- `post-commit` assigns the pending runs recorded on the new commit's first
  parent to the new commit. If a verification hook blocks a commit, Git creates
  no commit and the runs stay pending for the next one.
- `post-merge` does the same for a merge commit it created. The runs of the
  merge commit's own `commit-msg` hook therefore attach to the merge commit.
  After a fast-forward, also of `git pull --rebase` without local commits, it
  moves the pending runs to the new `HEAD`.
- `post-rewrite` moves the runs to the commit that replaces a rewritten one and
  merges the lists when several commits become one. It keeps up to 100 runs per
  commit, the newest. It ignores a replacement that a remote-tracking
  reference already contains, such as a commit that is already upstream.

Runs follow these rewrites to the commit that exists afterwards: amend, rebase
including `git pull --rebase`, squash, fixup, reword, drop and merges. A drop
leaves the runs of the dropped commit behind. A split commit hands its runs
to the last part only. Runs do not follow a cherry-pick, which keeps them on
the source commit, a reset followed by a new commit, a rewrite on the code
platform such as a squash or rebase merge, or a commit that was never pushed.

At `pre-push`, the CLI sends one push record to the gateway after the
verification. It contains the repository, the ID of the `pre-push` run when one
exists, the updated references and the outgoing commits in push order, each with
its assigned run IDs. The record holds up to 20 reference updates and 100
commits with at most 1,000 run IDs in total, and states when it left commits
out. Delivery uses the same gateway, API key and timeout as hook attestations,
makes one attempt and never blocks the push. A delivery failure only produces a
warning.

A push record describes the outgoing commits of a `pre-push` run. It does not
say that the remote accepted them, because `pre-push` also runs for a push that
the remote then rejects. After a rejected push you typically rebase and push
again; the runs follow the rewrite and the next push record replaces the earlier
link.

The ledger turns each run of a record into a link. It matches a link to an
attestation by run ID, repository and authenticated sender, and the newest
matching link wins. In the [cockpit](cockpit.md#view-the-reported-evidence),
the **Attestations** tab shows the linked commit when the attestation has no
reported commit. The attestation detail shows the full ID under
**Commit linked by the sender's local hook**, and the
[commit page](cockpit.md#inspect-a-commit) shows the pushes that contained the
commit.

Push records need CLI v4.3.0, [Gateway v2.3.0](gateway.md#authorize-submissions)
and Ledger v1.22.0. The commit page shows them from Ledger v1.23.0 and
Cockpit v1.14.0. A CLI older than v4.3.0 sends a commit link from `post-commit`
instead, which the gateway and ledger still accept, but it does not follow
rewrites.

## Ownership and conflicts

Managed hooks are delimited by `# BEGIN PLEASE MANAGED` and
`# END PLEASE MANAGED` markers, and an ownership line ties them to the common
Git repository. An existing executable `#!/bin/sh` hook receives a managed
section after its shebang and keeps the rest of its content. Everything else is
a conflict and `please sync` stops before writing anything: other shebangs,
hooks that are not executable, malformed or duplicate markers, symlinks and
hooks owned by another repository. Resolve the conflict by hand and run
`please sync` again. Do not copy managed hooks between repositories; each clone
generates its own.

Git decides the effective hooks directory, including `core.hooksPath` and
worktrees. A custom directory must lie inside the working tree. Linked
worktrees share the common hooks directory and must agree on the mappings.
Changing or removing a mapping only touches the managed sections.

Updating several hook files is not one atomic transaction. After an
interruption, inspect the reported paths and run `please sync` again. Remove
leftover `.please-hook-*` files once no other synchronization is running.

## Limits

Local hooks can be skipped with `--no-verify`, and they verify the working tree,
not the exact staged index or the commit being pushed. Run the same execution
points on a clean checkout in CI to close that gap.

Commit links are self-reported associations. They carry no rule results and
do not count as commit evidence. They follow local rewrites only, not
platform-side rewrites such as a squash merge.
