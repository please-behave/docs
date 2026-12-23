# Version rules and understand verification

A registered version tells a reader which rule files produced a result. This
page explains how to choose versions, what the cockpit's **verified** covers
and how to declare code that a rule shares with others. See
[Register rule and Rule Set versions](registering-rules.md) for the registration
workflow.

You need it when you publish rules that others run.

## Choose a version

A rule or Rule Set [version](configuration.md#rule-version) has the form `A.B`
or `A.B.C`. Each part is a non-negative integer. `A.B` reads as `A.B.0`, so
`1.2` and `1.2.0` are the same version. Registering one while the other exists
repeats that version. Moving from two parts to three parts therefore needs a
new number, for example `1.3.0` after `1.2`.

Versions compare numerically part by part. The newest version is the highest,
not the one registered last. You can register a lower version after a higher
one, for example a patch to an older line. It is never the newest.

Please Behave does not enforce an increase. A version records your judgment of
the change and makes no claim that the behavior is reproducible.

### Rules

| Part | Raise it for | Example |
| --- | --- | --- |
| PATCH | Changes that do not intend to change results: tests, documentation, refactoring, clearer wording. | `1.2.0` to `1.2.1` after adding a test. |
| MINOR | Changed behavior: stricter or looser, a new parameter. | `1.2.1` to `1.3.0` after the check also rejects empty files. |
| MAJOR | A replaced engine or a fundamentally different result. | `1.3.0` to `2.0.0` after replacing a shell script with a different tool. |

With two parts, B covers both PATCH and MINOR.

### Rule Sets

| Part | Raise it for | Example |
| --- | --- | --- |
| PATCH | A new description or knowledge text, a rename you judge minor, or a patch of a member. | `1.0.0` to `1.0.1` after a member's patch. |
| MINOR | An added or removed member, or a member's changed behavior. | `1.0.1` to `1.1.0` after adding a member. |
| MAJOR | A substantial exchange of members, or a member's major change. | `1.1.0` to `2.0.0` after replacing most members. |

### Change the version with the content

Anything the [digest](#what-verified-covers) covers needs a new version. A
`conflict` at registration means the version is registered with different
content, so the change is missing a new version. The original registration
stays in place.

## What verified covers

The digest of a rule covers:

- the rule identity and version
- the parsed `rule.toml`, so comments, formatting and the order of tables do not
  change it
- the review prompt and the `rule.yaml` knowledge document
- every Git-tracked file in the rule directory, including tests and
  documentation. Subdirectories that are themselves rule or Rule Set
  directories are excluded.
- the tracked files of [shared paths](#share-code-between-rules)

Line endings are normalized before hashing, and file modes and timestamps do
not count. A symbolic link among the covered files means the rule has no digest.
The digest of a Rule Set covers its parsed `ruleset.toml` except the version,
its knowledge document and its members with their versions, digests and
execution points.

The digest does not cover the environment:

- host tools such as a JDK, Gradle or Python
- tools pinned in a Rule Set's `mise.toml`
- review adapters
- registry packages, unless a lockfile in the rule directory pins them
- the checked repository

Verified therefore means that the registered rule files ran. It does not mean
that the outcome is reproducible.

### Why a result shows as unverified

- **Mismatch.** A registration exists for the identity and version, but the
  reported digest differs. A local run digests the files Git tracks with their working-tree
  content. An uncommitted change to a covered file shows as a mismatch, and
  `please register` fails until you commit it.
- **Unregistered.** The result carries no version, or the ledger has no
  registration for that identity and version in the same digest format. Rules
  of your own project need a registration from your project's CI. A rule
  sourced only from a local path or file URL has no publishable identity.
  Results from a CLI before v3 keep an older digest format.

If the rule version is missing from the registry, ask the rule owner to
[register it](registering-rules.md). If the result came from a CLI that uses
an older digest scheme than the registration, update the CLI and run and
publish the check again. For a mismatch, use the registered rule files, or
give changed files a new version and register it before running again.

The identity is the source repository, the directory of the rule in it and the
rule ID. The ledger keeps unverified results and checks them again when they are
read, so a later matching registration can verify an earlier result without a
new report. Verification is independent of the outcome: a failed check can be
verified.

## Share code between rules

A check command can reference files outside its rule directory with
`@source/`. Declare these files in `rule.toml` so that the digest covers them:

```toml
id = "shell-lint"
version = "1.0.0"
description = "Lint the shell scripts of the repository"
run_at = ["pre-push"]
shared_paths = ["tools/lint", "config/shellcheckrc"]

[check]
command = "sh @source/tools/lint/run.sh"
```

Each entry is a file or a directory of the repository that owns the rule. It
must exist, hold tracked files, stay out of `.please/` and Rule Set directories
and contain no `..`. Every `@source/` argument of the command must lie inside
the rule directory or a declared path. Otherwise the rule has no digest and
registration fails with the argument named.

A change in a shared path changes the digest of every rule that declares it.
Give each of those rules a new version.

## Rules at the repository root

A rule directory at the repository root is allowed. It covers the whole
repository, so every commit needs a new version. Use it only for a repository
that consists of that one rule.
