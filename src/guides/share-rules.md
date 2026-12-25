# Share rules

Several repositories can use the same rules from one place. You publish them as a
versioned **Rule Set** in a Git repository, and the others import it. This guide
follows `example-org`, which keeps its rules in the repository `standards` and
uses them in `shop`.

To use a set that exists already, go to [Import a Rule Set](#import-a-rule-set).

## Create the repository

`standards` looks like this:

```text
standards/
  .please/config.toml
  rules/checks/readme/      rule.toml, rule.yaml
  rules/checks/changelog/   rule.toml, rule.yaml, index.sh
  sets/baseline/            ruleset.toml, ruleset.yaml
```

The rules are outside `.please/`, so they are offered to others and do not run in
`standards` itself. You find all files in the
[examples](https://github.com/please-behave/docs/tree/main/examples/standards).
Remove the ending `.example` from the files you copy.

`.please/config.toml` allows the repository to register its versions:

```toml
{{#include ../../examples/standards/config.toml.example}}
```

`rules/checks/changelog/rule.toml` is a normal rule with a version. It needs no
`run_at`, because the set decides:

```toml
{{#include ../../examples/standards/rules/checks/changelog/rule.toml.example}}
```

`sets/baseline/ruleset.toml` names the rules by their directory, counted from the
root of the repository:

```toml
{{#include ../../examples/standards/sets/baseline/ruleset.toml.example}}
```

A set that is to become mandatory must run at `check`, since only results from CI
count.

## Say why

Each rule has a `rule.yaml` and each set a `ruleset.yaml` with the reasons. The
cockpit shows them to everybody whose build the rule stops. Both are required to
register a version. This is the one for the changelog:

```yaml
{{#include ../../examples/standards/rules/checks/changelog/rule.yaml}}
```

And this is the one for the set:

```yaml
{{#include ../../examples/standards/sets/baseline/ruleset.yaml}}
```

[Files](../configuration.md#reasons) lists all fields.

## Try it before you publish

Commit the files in `standards`. In a second repository beside it, import the set
by its relative path. If its `.please/config.toml` has a line `imports = []`, delete
that line first:

```toml
[[imports]]
git = "../standards"
path = "sets/baseline"
ref = "main"
```

```sh
please trust ../standards
please sync
please run
```

Then check in `standards` that the version could be registered. The command sends
nothing:

```sh
please register --dry-run
```

It looks at the latest commit and refuses changes that are not committed, a
missing version and missing reasons.

## Register the versions

Registering stores the fingerprint of each version on the server. Without it,
results are [unverified](../evidence.md#what-verified-means) and count for no
requirement. It happens in CI, because the server accepts it only from GitHub
Actions.

1. Ask your operator to [accept the repository](connect-a-repository.md#ask-your-operator),
   and create the secret `PLEASE_GATEWAY_URL`.
2. Save the workflow below in `standards` as `.github/workflows/register.yml`.
3. Push to the main branch, and give the commit a tag such as `v1.0.0` that others
   can import.

```yaml
{{#include ../../examples/workflows/register.yml}}
```

The summary of the job says for each version **created** or **unchanged**. These
answers need a step from you:

| Answer | Meaning | What to do |
| --- | --- | --- |
| Conflict | This version is registered with other content, which stays. | Give the changed rule or set a new version. |
| Invalid members | A rule of the set is not registered in exactly this form. | Fix the rule named in the message first. |

Registering and importing are separate. A tag makes a version available, and
registering makes its results count. A repository also registers its own local
rules this way, if you want them verified.

## Import a Rule Set

In `shop`, add this at the end of `.please/config.toml`:

```toml
[[imports]]
git = "https://github.com/example-org/standards.git"
path = "sets/baseline"
ref = "v1.0.0"
```

If the file has a line `imports = []`, delete it. Then:

```sh
please trust https://github.com/example-org/standards.git
please sync
please run --at check
```

- `path` is the directory of the set, and `ref` a tag, a commit or a branch. Take
  a tag or a commit. With a branch your rules change without a change of yours.
- **Trust is a decision.** Imported rules are programs that run with your rights.
  Look at them first. Trust covers the whole repository in every version. It is
  stored for your user account, so everybody does this once on each machine.
- `please sync` downloads the set. After that, runs work without a network. After
  a pull that changed an import, run `please sync` again.
- Git does the download with the access you have set up for it.

An imported rule cannot be changed or switched off. Some have parameters that you
[fill in at the import](../configuration.md#imports).

## Import in CI

CI must trust and fetch the import as well. This workflow replaces the one from
[Connect a repository](connect-a-repository.md#run-the-rules-in-ci):

```yaml
{{#include ../../examples/workflows/ci-with-imports.yml}}
```

If `standards` is private, give Git read access to it in a step before, for example
with the token of a GitHub App. The token that GitHub provides to the workflow
reads only its own repository.

## Try it in a pull request

To find out what a new set or version would demand, change the import on a branch
and open a pull request. CI runs the rules and shows what fails. The result is not
sent to the server, so nobody turns red. Fix what is needed in the same pull
request and merge it when it passes.

## Take a new version

Raise `ref`, run `please sync` and `please run --at check`, and commit. The page of
the Rule Set shows what [changed between two versions](../cockpit/rules.md#a-rule-set).
Tools such as Renovate can propose the new version for you.

## Number the versions

A version is `1.2` or `1.2.3`. `1.2` means the same as `1.2.0`. Every change of
what the [fingerprint covers](../evidence.md#what-verified-means) needs a new one,
even a corrected typing error in the reasons. If a rule of a set gets a new
version, the set needs one too.

| Raise | For a rule | For a set |
| --- | --- | --- |
| the last number | Nobody gets another result: clearer text, tests, tidying. | Descriptions, or a rule that raised its last number |
| the middle number | It judges differently, is stricter or looser, or has a new parameter. | A rule was added or removed, or judges differently |
| the first number | It was replaced by something fundamentally different. | Most of its content was exchanged |

Nothing enforces the choice, but policies compare the numbers: a requirement for
`1.1` is met by `1.1` and everything above it, including `2.0`.

If rules use a common script outside their directories, declare it in
[`shared_paths`](../configuration.md#shared-files).

## Stop offering a rule

Take it out of the set and publish a new version. Repositories that stay on the
older version keep running it. Registered versions stay on the server, because
older results refer to them.
