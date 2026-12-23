# Get started

This page takes you from an empty Git repository to a first saved report. You
need Git and the [Please Behave CLI](https://github.com/please-behave/cli/releases)
3.1.0 or later on your `PATH`. A repository without a commit, as created by
`git init`, is enough.

## First run

From the root of the repository, run:

```sh
please init
please sync --yes
please run
please status
```

- `please init` creates the [format 2 layout](configuration.md#files-and-validation)
  under `.please/` with one
  enabled check that passes, one disabled check that fails on purpose and one
  disabled review. It stops with exit code 2 and writes nothing if `.please/`
  already exists. It stages and commits nothing.
- `please sync` validates every file in `.please/`, including disabled Rules,
  and installs the Git hooks that your Rules require. The starter check runs at
  `pre-push`, so `sync` plans a `pre-push` hook. Without `--yes`, it shows the
  planned changes and asks for confirmation in a terminal. It runs no Rule.
- `please run` runs the enabled checks of the `pre-push` execution point and
  saves a numbered report in `.please/reports/`. The starter check passes
  without any adapter.
- `please status` reads the newest saved report without running anything and
  tells you whether it is still `CURRENT` for your working tree. Add `--details`
  for full findings and captured output.

## See a failure

Enable the failing check by setting `enabled = true` in
`.please/rules/checks/deliberately-failing/rule.toml`, then run it again.

```sh
please run
```

The run ends with `FAIL`, names the Rule that prevented success and exits with
code 1. Set `enabled` back to `false` when you are done.

## See it in the cockpit

The steps above work without a server. To have your repository appear in the
cockpit, your team needs the server components
([Operator](find-your-way/operator.md)). Then:

1. Install the Git hooks with `please sync`, so the rules run before a commit
   and a push.
2. Run the rules in CI and send the result with
   [`please publish`](cli.md#publish-a-report). The first CI run that arrives
   makes the repository checked.
3. Optionally, [bind a policy](cockpit/policies.md#bind-a-policy) to require
   Rule Sets. Without one, a repository is judged by its latest CI run only.

## Next steps

- Write your own checks and reviews, group them into Rule Sets and decide
  where they run in the [configuration guide](configuration.md).
- Learn how to preview, run and read results in [Running rules](running-rules.md).
- Let Git run your Rules for you with [Git hooks](git-hooks.md).
- Share results with your team by [publishing a report from CI](cli.md#publish-a-report).
