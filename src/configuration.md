# Files

This page lists every file that Please Behave reads and every field in it.
[Write rules](guides/write-rules.md) shows how to start.

If this page and the
[definitions of the command line](https://github.com/please-behave/cli/tree/main/why/contracts/configuration)
differ, the definitions are right.

## Overview

| File | Purpose | `kind` |
| --- | --- | --- |
| `.please/config.toml` | [Settings of the project](#project-settings) and imports | `please-behave/project` |
| `.please/rules/checks/<name>/rule.toml` | [A check](#checks) | `please-behave/rule` |
| `.please/rules/reviews/<name>/rule.toml` | [An AI review](#reviews), with its prompt beside it | `please-behave/rule` |
| `.please/rulesets/<id>/ruleset.toml` | [A Rule Set](#rule-sets) | `please-behave/rule-set` |
| `.please/adapters/<id>/adapter.toml` | [An adapter](#adapters) | `please-behave/adapter` |
| `rule.yaml`, `ruleset.yaml` | [The reasons](#reasons), beside the definition | |
| `policy.toml` | [A policy](#policies), in any directory of a repository | `please-behave/policy` |
| `assignments/<name>/assignment.toml` | [A part of a policy](#policies), beside `policy.toml` | `please-behave/policy-assignment` |
| `.please/reports/` | Saved reports, not in Git | |

In a repository that shares rules, rule directories can be anywhere, as long as each
lies directly in a directory named `checks` or `reviews`. A Rule Set can be in any
directory.

Every TOML file starts with its `kind` and with `format = 2`, before the first table.
Unknown fields are errors, also in rules that are switched off. Symbolic links are not
followed. `please sync` checks all files.

## Project settings

Only `kind`, `format` and `project` are required in `.please/config.toml`. An older
file may contain `imports = []`, `targets = []`, `adapter_imports = []` or an
`[execution_points]` table with an empty list. Delete these before you add entries of
the same name, or the file is rejected with `duplicate key`.

| Field | Default | Meaning |
| --- | --- | --- |
| `project` | required | Name shown in plans and reports |
| `default_adapter` | none | Adapter for reviews that name none, at most 80 characters |
| `max_display_files` | `5` | Changed files that `please status` lists, 1 to 5 |
| `execution.max_parallel` | `4` | Checks that run at the same time, at least 1 |
| `execution.fail_fast_terminate_running_instances` | `false` | With `--fail-fast`, also stops checks that are running. They end as `CANCELLED`. |
| `execution.fail_fast_termination_grace_seconds` | `5` | Time such a check has to end by itself, 1 to 3600 |
| `execution_points.custom` | `[]` | Names of your own checkpoints: lowercase letters, digits, `-` and `_`, at most 80 characters |
| `report.retain_runs` | `10` | Saved reports to keep, 1 to 10000 |
| `context.retain_runs` | `10` | Earlier [run contexts](#run-context) to keep, 1 to 10000 |
| `context.max_section_bytes` | `10485760` | Limit for each part of a run context, 1024 to 1073741824 |
| `review.max_scope_files` | `200` | Files that one review may cover, 1 to 2000. A review above it ends as `ERROR`. |

### Publish

| Field | Default | Meaning |
| --- | --- | --- |
| `publish.run_at` | `[]` | Git hooks that send their result: `pre-commit`, `commit-msg`, `pre-push` |
| `publish.repository` | from `origin` | Name of the repository, such as `github.com/example-org/shop`, at most 2048 characters |
| `publish.retry_seconds` | `0` | Seconds for which a command repeats deliveries that the server did not take, 0 to 240. `0` tries once. |

### Targets

Each `[[targets]]` names a place to which the repository deploys. At most 100.

| Field | Default | Meaning |
| --- | --- | --- |
| `name` | required | Up to 64 letters, digits, `.`, `_` and `-`, starting with a letter or digit. Upper and lower case differ. |
| `description` | none | At most 512 characters. The first one registered stays. |

## Imports

Each `[[imports]]` in `.please/config.toml` takes over one Rule Set.

| Field | Default | Meaning |
| --- | --- | --- |
| `git` | required | Address for Git, or a path relative to your project. No credentials in it. |
| `path` | required | Directory of the set in that repository, `"."` for its root |
| `ref` | required | Tag, commit or branch |
| `rule_parameters` | `{}` | Values for [parameters](#parameters) of the imported rules |
| `execution_points` | `{}` | Translates custom checkpoints of the set into yours |

Tables below belong to the import above them:

```toml
[[imports]]
git = "https://github.com/example-org/standards.git"
path = "sets/baseline"
ref = "v1.0.0"

[imports.rule_parameters.commit-message]
scopes_file = "commit-scopes.txt"

[imports.execution_points]
scan = "audit"
```

A custom checkpoint of the set that you do not translate must exist in your
`execution_points.custom`. You may import the same set twice with other values. Both
then run.

Downloaded repositories are kept in `~/Library/Caches/please` on macOS and
`~/.cache/please` on Linux, or below `XDG_CACHE_HOME`. If one is damaged, delete it and
run `please sync`. Trust is stored in `please/trust.toml` below `~/.config` or
`XDG_CONFIG_HOME`. It applies to one address: the HTTPS and the SSH address of a
repository need it separately. A download ends after 60 seconds.

### Adapter imports

Each `[[adapter_imports]]` takes over one adapter.

| Field | Default | Meaning |
| --- | --- | --- |
| `id` | required | Name by which reviews select the adapter |
| `git` | required | As for a Rule Set |
| `path` | required | Directory with its `adapter.toml` |
| `ref` | required | As for a Rule Set |

## Fields of every rule

| Field | Default | Meaning |
| --- | --- | --- |
| `id` | required | Up to 80 letters, digits, `-` and `_`. Unique in the repository, not starting with `please-`. |
| `description` | required | What the rule expects |
| `name` | the `id` | Name for display, at most 80 characters |
| `version` | none | `A.B` or `A.B.C`, at most 64 characters, required to register |
| `run_at` | `[]` | Checkpoints. Ignored if a Rule Set names the rule. |
| `enabled` | `true` | `false` keeps the rule from running |
| `parameters` | `{}` | [Inputs](#parameters) of the rule |
| `shared_paths` | `[]` | [Files outside its directory](#shared-files) that it uses, at most 64 entries with 256 characters each |

A rule has either a table `[check]` or a table `[review]`. A rule keeps its identity
as long as its repository, directory and `id` stay the same. Moved or renamed, it is a
new rule without a history.

## Checks

| Field | Default | Meaning |
| --- | --- | --- |
| `check.command` | required | The command with its arguments |
| `check.timeout_seconds` | `30` | 1 to 3600. After that the check ends as `ERROR`. |
| `check.resource` | none | Checks with the same word never run at the same time |
| `check.trigger.changed_files` | required in a trigger | [Patterns](#triggers). At a Git hook the check runs only if a changed file matches. |
| `depends_on` | none | A list at the top level with the `id` of each check that must pass first |

### The command

A command is split into words and started without a shell. Quotes group words, and a
backslash escapes the next character. Unquoted `|`, `&`, `;`, `<`, `>`, `(`, `)`, `#`,
`$` and backticks are errors. `*` and `~` have no special meaning. It runs in the root
of the repository, without standard input.

These words are replaced if they stand alone:

| Word | Becomes |
| --- | --- |
| `@rule/<path>` | A file in the directory of the rule |
| `@source/<path>` | A file in the repository that the rule comes from |
| `@repo/<path>` | A file in the repository that is checked |
| `@param/<name>` | The value of a [parameter](#parameters) |
| `@context` | The path of the [run context](#run-context) |

`--file=@repo/data` is not replaced. Write `@@` for a word that starts with `@`.
A path that does not exist ends the check as `ERROR`.

### Dependencies

`depends_on = ["build"]` does not select `build`. It must be enabled and belong to the
same checkpoint. If it does not pass, the check that depends on it ends as `NOT_RUN`.
Reviews cannot take part in dependencies.

## Reviews

| Field | Default | Meaning |
| --- | --- | --- |
| `blocking` | `true` | At the top level. `false` makes the review advisory. |
| `review.prompt` | required | A Markdown file in the directory of the review |
| `review.adapter` | `default_adapter` | Name of the adapter |
| `review.trigger.changed_files` | required in a trigger | [Patterns](#triggers) that start the review and limit what it sees |
| `review.include_content` | `true` | Sends the content of the changed files, at most 256 KiB |
| `review.include_change_set` | `false` | Sends the difference, at most 32 KiB |
| `review.context` | `[]` | Up to 32 more documents, each a table with the next two fields |
| `review.context.path` | required | A Markdown file of the repository |
| `review.context.headings` | `[]` | Only these sections of it |
| `review.parameters` | `{}` | Settings that replace those of the adapter |

A review with more content than allowed ends as `ERROR` before anything is sent.
`blocking = false` does not cover mistakes in the configuration. They always stop the
run.

All documents of the context together may have 64 KiB:

```toml
[[review.context]]
path = "docs/architecture.md"
headings = ["Boundaries"]
```

A review at `commit-msg` gets the message with its line numbers. It runs only in the
hook and not with `please run --at commit-msg`.

## Triggers

`changed_files` holds 1 to 64 patterns for paths, counted from the root of the
repository. `*` stands for any characters within one part of a path, `?` for one, and
`**` as a whole part for any number of directories, as in `src/**`.

| Checkpoint | Changed files |
| --- | --- |
| `pre-commit`, `commit-msg` | What is staged |
| `pre-push` | What the pushed commits change |
| `check` and custom checkpoints | For reviews, what changed since `PLEASE_CHANGE_BASE`. Without it, reviews stop the run. Checks always run here. |

A deleted file counts as changed. Without a trigger, a review runs if anything changed.

## Parameters

A rule can ask the repository that uses it for a value:

```toml
[check]
command = "sh @rule/index.sh @param/scopes_file"

[parameters.scopes_file]
type = "file"
required = true
description = "Allowed scopes of a commit message"
value = "commit-scopes.txt"
```

| Field | Default | Meaning |
| --- | --- | --- |
| `type` | required | `string`, or `file` for an existing file of the repository that is checked |
| `required` | `false` | Whether a value must be given |
| `description` | none | Explains it to the user of the rule |
| `value` | none | The value. A shared rule leaves it out, and each [import](#imports) supplies it. |

A command that uses a parameter without a value ends as `ERROR`.

## Shared files

If a command uses `@source/` for files outside the directory of its rule, list these
files or directories in `shared_paths`. The
[fingerprint](evidence.md#what-verified-means) then covers them.

```toml
shared_paths = ["tools/lint", "config/shellcheckrc"]
```

Each entry must be tracked by Git and lie outside `.please/` and outside
Rule Sets. If a shared file changes, every rule that lists it needs a new version.

## Rule Sets

| Field | Default | Meaning |
| --- | --- | --- |
| `id` | required | Up to 80 lowercase letters, digits, `-` and `_` |
| `description` | required | What the set is for |
| `run_at` | required | Checkpoints of its rules |
| `rules` | required | Directories of the rules, counted from the root of the repository |
| `name` | the `id` | Name for display, at most 80 characters |
| `version` | none | `A.B` or `A.B.C`, required to register |

Instead of a directory, an entry can be a table that gives one rule other checkpoints:

```toml
rules = [
  "rules/checks/readme",
  { id = "rules/checks/changelog", run_at = ["check"] },
]
```

A rule that several sets of one repository name runs once, at the checkpoints of all of
them. A set always applies. To stop using it, delete it. A set can bring adapters in
`adapters/<id>.toml` beside its `ruleset.toml`.

## Reasons

`rule.yaml` and `ruleset.yaml` say why something exists. They are required to register,
and the cockpit shows them.

| `rule.yaml` | Content |
| --- | --- |
| `purpose` | Required. What the rule achieves. |
| `problem` | Required. What happens without it. |
| `value` | Required. What it brings. |
| `conditions` | Required. A list with `statement` and `rationale`. |
| `placement` | Required. Why the rule is shared or local. |
| `success_criteria`, `limitations`, `references` | Lists of texts |
| `exceptions` | A list with `description` and `rationale` |
| `out_of_scope` | A list with `description` and optionally `owner`, the ID of the rule in charge, at most 80 characters |
| `blocking_rationale` | Why a failure blocks |
| `parameters` | A text for each parameter |

| `ruleset.yaml` | Content |
| --- | --- |
| `purpose` | Required. What the set achieves. |
| `audience` | Required. Whom it is for. |
| `commonality` | Required. What its rules have in common. |
| `rules` | Required. Every rule with `rule`, its ID of at most 80 characters, and `role`. |
| `admission` | Required. A list: when a new rule belongs here. |
| `execution_points` | Required. Why the rules run where they do. |
| `excluded` | A list with `description`, `rationale` and optionally `ruleset` |
| `complements` | A list with `ruleset` and `rationale` |
| `references` | A list of texts |

## Adapters

| Field | Default | Meaning |
| --- | --- | --- |
| `command` | required | The program, started without a shell in the root of the repository |
| `args` | `[]` | Its arguments |
| `timeout_seconds` | required | 1 to 3600, or `0` for no limit |
| `requirements.env` | `[]` | Names of variables that must be set. Never values. |
| `requirements.executables` | `[]` | Programs that must exist |
| `parameters` | `{}` | Settings for the adapter, such as a model. Please Behave passes them on. |

The name of the directory is the name of the adapter. In an adapter taken over with
`[[adapter_imports]]`, `command`, `args` and `requirements.executables` can use
`@adapter/` for its directory, `@source/` for its repository and `@repo/` for yours.

## Policies

[Make rules mandatory](guides/make-rules-mandatory.md) has a complete example.

| Field of `policy.toml` | Meaning |
| --- | --- |
| `version` | Accepted without effect, at most 64 characters. A policy needs none. |
| `classes` | Required. A group of repositories with `type`, and `name` and `values` or `repositories`, depending on the [type](guides/make-rules-mandatory.md#choose-the-repositories). The name of a repository has at most 256 characters. |
| `assignments` | Required, may be empty. A list with `rule_set`, `classes`, whose names have at most 128 characters, and `stages`. |
| `assignments.rule_set` | Required. `source`, the repository such as `github.com/example-org/standards`, and `path`, the directory of the set, at most 256 characters each, and `id`, at most 128 |
| `assignments.stages` | Required. A list with `date` and `minimum_version`, at most 64 characters. Each date once, and the version never decreases. |
| `waivers` | A list with `repository`, at most 256 characters, `rule_set`, `reason`, at most 1024 characters, and `expires`. One for each repository and set. |

An `assignment.toml` takes the requirements of one Rule Set out of `policy.toml`. Its
values have the same form and limits:

| Field of `assignment.toml` | Meaning |
| --- | --- |
| `rule_set` | Required. The Rule Set of the file. Two files of a policy cannot name the same one. |
| `assignments` | Required, not empty. A list with `classes` and `stages`. |
| `waivers` | A list with `repository`, `reason` and `expires`. |

By default a policy may have 100 classes, 100 assignments, 256 stages and 256 waivers, and each
class can list 256 repositories. Your operator can change these limits.

## Run context

A check with `@context` and every adapter get a file with facts about the run: the
commit, staged and other changes, the commit message at `commit-msg`, and the pushed
commits at `pre-push`. It is JSON and
[described here](https://github.com/please-behave/cli/blob/main/why/contracts/run-context/document.md).
Treat it as read-only, and look at its fields for truncation before you rely on it.

## Migrate from format 1

A project with no `format` in `.please/config.toml`, or with `format = 1`,
uses the legacy layout. The CLI no longer accepts it and rejects definitions
without document headers, imported ones included. Make the following changes
together.

1. Move each check and review directory from `.please/checks/` or
   `.please/reviews/` to `.please/rules/checks/` or `.please/rules/reviews/`.
   Include the scripts, prompts and any `rule.yaml` files.
2. Move each `.please/rule-sets/<id>.toml` to
   `.please/rulesets/<id>/ruleset.toml`. For registration, put a
   `ruleset.yaml` beside each definition, using the knowledge for that set from
   the legacy shared `.please/rule-sets/ruleset.yaml`. Replace each member's
   Rule ID with its repository-relative directory, for example
   `".please/rules/checks/readme"`. For a member table, replace the value of
   `id` with that path and keep its `run_at` override.
3. Move each `.please/adapters/<name>.toml` to
   `.please/adapters/<name>/adapter.toml`. If you have a default
   `.please/adapter.toml`, move it to a profile directory with an unused name,
   for example `.please/adapters/default/adapter.toml`, and add
   `default_adapter = "default"` at the top level of `.please/config.toml`.
4. Add the [document headers](#overview) to the project and its local
   definitions. Update references to moved paths in commands, trigger patterns
   and CI workflows. Rule-relative references such as `@rule/index.sh` still
   resolve inside the moved directory. Remove the legacy directories and any
   remaining legacy configuration files after migrating their contents.
5. Run `please sync --yes` and preview the assignments with
   `please run --at pre-push --plan`. If you register versions, commit the
   migration and run `please register --dry-run` before
   [registering in CI](guides/share-rules.md#register-the-versions).

Moved Rules and Rule Sets have new registered identities because their paths
changed. Prior registrations and published results keep their old identities.
