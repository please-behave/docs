# Write rules

A rule states one expectation. This guide goes from a one-line check to a group
of rules. Every field is listed in [Files](../configuration.md).

## Decide where it runs

A rule runs at a **checkpoint**, which you name in `run_at`:

| Checkpoint | When | Good for |
| --- | --- | --- |
| `pre-commit` | Before Git creates a commit | Very fast rules, such as formatting |
| `commit-msg` | When the commit message is written | Rules about the message |
| `pre-push` | Before a push | Everything that should be found before CI |
| `check` | In CI, or when you call it | Everything that must hold on the main branch |

A rule that matters belongs to `check`, because a Git hook can be skipped. Most
rules use `["pre-push", "check"]`. You can also
[define your own](../configuration.md#project-settings), such as `release`.

## Write a check

A check is a directory in `.please/rules/checks/` with a `rule.toml`. If one
command decides, this is all you need:

```toml
kind = "please-behave/rule"
format = 2
id = "tests"
name = "Tests pass"
description = "All unit tests pass"
run_at = ["pre-push", "check"]

[check]
command = "cargo test --locked"
timeout_seconds = 600
```

The command runs in the root of the repository. It is not run by a shell, so
pipes, `&&`, `*` and `$NAME` do not work in it. Put such logic into a script beside
`rule.toml` and call it with `command = "sh @rule/index.sh"`. `@rule` stands for the
directory of the rule.

```sh
{{#include ../../examples/standards/rules/checks/changelog/index.sh}}
```

The exit status is the result:

| Exit status | Result | Use it when |
| --- | --- | --- |
| 0 | Passed | The expectation holds. |
| 1 | Failed | The code violates the rule. |
| anything else | Could not run | Your script or a tool broke. |

Keep the last two apart, because a reader acts differently on each. The script
above passes on the status of `grep`, which is 1 for no match and 2 for an error.
Python and many other tools exit with 1 when they crash. Catch this and exit
with 2.

Print what is wrong and what to do. The reader sees the output in the terminal or
in the CI log. Never print secrets: the output is stored in the local report.

## Try it

```sh
please sync
please run --at check --checks-only
please status --details
```

`please sync` finds mistakes in the files. Then break the expectation on purpose
and run again. A rule that you have never seen fail may check nothing.
`please run --at check --plan` shows what would run without running it.

## Make it fast

- **Run it only when it matters.** With a trigger, a check runs in a Git hook only
  when a matching file changed. At `check` it always runs.

  ```toml
  [check.trigger]
  changed_files = ["src/**", "Cargo.lock"]
  ```

- **Keep apart what collides.** Checks run at the same time. Give those that share
  a build directory the same `resource`, and they run one after the other.
- **Do not start what cannot succeed.** `depends_on = ["build"]` runs a check only
  after `build` passed.

## Group rules

A Rule Set names several rules and says where they run. Put it into
`.please/rulesets/<id>/ruleset.toml`:

```toml
kind = "please-behave/rule-set"
format = 2
id = "quality"
description = "Quality of this repository"
run_at = ["pre-push", "check"]
rules = [
  ".please/rules/checks/readme",
  { id = ".please/rules/checks/tests", run_at = ["check"] },
]
```

For the rules it names, the set decides where they run, and their own `run_at` is
ignored. Inside one repository a set only saves repetition. It becomes important
when you [share rules](share-rules.md).

## Write it so that others accept it

- **One expectation for each rule.** Then its name tells what is wrong.
- **A rule rests on a decision** the team has made. It does not replace one.
- **Look at what already runs.** Call the linter or the test tool you have, instead
  of repeating its work.
- **Prefer a check to a review.** A check is faster, costs nothing and gives the
  same answer every time.

For a question that only judgement can answer, [let AI review](let-ai-review.md).
