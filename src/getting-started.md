# Get started

In about ten minutes you see a rule pass and fail in a repository of your own.
You need Git and a terminal on macOS or Linux, and no server.

## Install the command line

1. Download the archive for your system and the file `SHA256SUMS` from the
   [releases](https://github.com/please-behave/cli/releases). `darwin` stands for
   macOS, `aarch64` for Apple silicon and ARM64.
2. Compare the checksum of the archive with its line in `SHA256SUMS`. Use
   `shasum -a 256 <archive>` on macOS and `sha256sum <archive>` on Linux.
3. Extract the archive and move the file `please` to a directory on your `PATH`.

```sh
please --version
```

The program needs nothing else but the tools that your rules call. macOS may
refuse a download that is not notarized. If you trust it after comparing the
checksum, allow it in the system settings under *Privacy & Security*.

## Run the first rules

Change to the root of a Git repository. An empty one, made with `git init`, is
enough.

```sh
please init
please sync
please run
```

- `please init` creates the directory `.please/` with a check that passes, a
  check that fails on purpose and an AI review. The last two are switched off.
- `please sync` reads all files in `.please/`, reports mistakes and installs the
  Git hooks your rules need. Here it asks whether it may create a `pre-push`
  hook. Answer yes, or pass `--yes`.
- `please run` runs the rules that belong to a push and saves a report:

```text
[1/1] PASS    · always-ok — Example deterministic pass · 0.1 s
Progress: 1/1 completed · 0 running
PASS · 1 rules · 0.8 s · report 1
```

## Write a rule of your own

This rule asks for a README. Save it as
`.please/rules/checks/readme/rule.toml`:

```toml
kind = "please-behave/rule"
format = 2
id = "repository-readme"
name = "README present"
description = "The repository has a README with content"
run_at = ["pre-push", "check"]

[check]
command = "test -s README.md"
```

`run_at` says when the rule runs: `pre-push` before a push and `check` in CI.
Run it in a repository without a README, or empty the file for a moment:

```sh
please sync
please run
```

```text
FAIL · 2 rules · 1 failed · 0.8 s · report 2

1 rule prevented success · first: README present · FAIL
  Check reported a violation; inspect captured output with please status --details
```

With the hook in place, `git push` runs the same rules and stops at this point.
Write a line into `README.md` and run `please run` again: it passes.

## Look at a report again

```sh
please status
please status --details
```

`please status` shows the newest report without running anything, and says
`CURRENT` when your files are still those of the run and `STALE` when they
changed. `--details` adds the output of each rule. Reports stay on your machine.

## Keep it

Delete the examples you do not need, `.please/rules/checks/always-ok`,
`.please/rules/checks/deliberately-failing` and
`.please/rules/reviews/product-consistency`. Then commit `.please/`. Everybody
who clones the repository installs the hooks with `please sync`.

## Next

- [Write rules](guides/write-rules.md): scripts, triggers, groups of rules.
- [Connect a repository](guides/connect-a-repository.md): run the rules in CI and
  see the result in the cockpit.
