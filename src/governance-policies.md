# Governance policies

A governance policy declares which Rule Set versions the repositories of an
owner are expected to run, and from which date. You write it as a
`policy.toml` file in Git, register it from CI like a rule, and an
organization administrator binds it to the organization in the
[cockpit](cockpit.md#manage-organization-policies). The policy stays in code,
so changes to it are reviewed like any other change.

## Write a policy document

A policy is a `policy.toml` file in any directory of any repository. It must
not sit inside a Rule or Rule Set directory. The
[example policy](https://github.com/please-behave/docs/blob/main/examples/governance/policy.toml)
shows all selectors:

```toml
kind = "please-behave/policy"
format = 2
version = "1.0"

[classes.everyone]
type = "all"

[classes.mobile]
type = "attribute"
name = "team"
values = ["mobile", "web"]

[classes.pilots]
type = "repositories"
repositories = ["github.com/example-org/sample-app"]

[[assignments]]
rule_set = { source = "github.com/example-org/standards", path = "sets/lint", id = "lint" }
classes = ["everyone"]
stages = [
  { date = "2027-01-01", minimum_version = "1.0" },
  { date = "2027-04-01", minimum_version = "1.2" },
]

[[assignments]]
rule_set = { source = "github.com/example-org/standards", path = "sets/security", id = "security" }
classes = ["mobile", "pilots"]
stages = [
  { date = "2027-02-01", minimum_version = "2.0" },
]
```

The header declares `kind = "please-behave/policy"`, `format = 2` and the
policy's own `version` in `A.B` or `A.B.C` form. The version belongs to the
policy and is independent of the Rule Set versions it names.

### Classes

`classes` maps a class ID to a selector that picks repositories of the owner.

| `type` | Selects | Fields |
| --- | --- | --- |
| `all` | Every repository of the owner. | None. |
| `attribute` | Repositories whose attribute has one of the listed values. On GitHub, attributes are custom properties. | `name` and a nonempty `values` list. |
| `repositories` | The listed repositories. | A nonempty `repositories` list of normalized repository identities, such as `github.com/example-org/sample-app`. |

### Assignments and stages

An assignment names a Rule Set by its repository (`source`), the directory of
its definition (`path`) and its `id`, the `classes` it applies to, and its
`stages`. A stage gives a `minimum_version` that takes effect on a `date`.
Write the date as a UTC calendar date, such as `"2027-04-01"`. A TOML local
date also works.

- The most recent stage whose date has passed is **in force**. Stages with a
  later date are **announced**.
- Stages and assignments are unordered. Within an assignment every date is
  unique, and the minimum versions stay the same or increase from one date to
  the next.
- An assignment can name several classes. Every class an assignment names must
  be declared in `classes`.

A policy with an empty `assignments` list is valid. It assigns nothing.

### Version a policy

Change the policy's `version` with every change you want to register. The
highest registered version is the current one. Versions compare numerically as
for [Rule Sets](versioning-rules.md#choose-a-version), so `1.10` is higher than
`1.9` and `1.0` equals `1.0.0`.

The same version with different content is a conflict, and the first
registration of a version stays. The registration digest covers the parsed
document without `kind` and `format`. Comments, formatting and the order of
classes, assignments and stages do not change it.

## Register a policy

Registering a policy records it. It does not put the policy into effect for
anyone. Registration happens in CI from the repository that holds the file,
using the same [GitHub OIDC](cli.md#authenticate-with-github-oidc)
authentication and gateway as for rules.

A policy is identified by its **repository**, its **directory** and its
**branch**. The branch is taken from the workflow's verified `ref`, so a push
to `main` registers a policy for `main`.

Check the files locally first, from the root of the checkout:

```sh
please register --dry-run
```

The dry run validates every committed `policy.toml` against its schema and the
documented bounds, and sends nothing. Commit the file first: the command
refuses staged or unstaged changes to a policy.

### Register from a governance repository

If your governance repository already has a `.please/` configuration, the
workflow from [Register rule and Rule Set versions](registering-rules.md#register-from-github-actions)
registers its policies as well. `please register` sends every `policy.toml` of
the checkout after the rules, Rule Sets and deployment targets. Where the
repository has no `.please/`, use the register-only workflow below.

Each policy reports `created`, `unchanged` or `conflict` with its version and
directory. A conflict fails the command with exit status `2`. Raise the policy's
`version`, commit and rerun CI.

### Register without `.please/`

A repository that only holds policies needs no `.please/` directory. Set
`register: 'true'` and `run: 'false'` on the Action. Without
`.please/config.toml` the CLI registers only policies and takes the repository
identity from the checkout's network Git remote `origin`.

```yaml
name: Register policies
on:
  push:
    branches: [main]
permissions:
  contents: read
  id-token: write

jobs:
  register:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7
        with:
          persist-credentials: false
      - uses: please-behave/action@<action-commit-sha>
        with:
          version: v4.1.0
          run: 'false'
          register: 'true'
          gateway-url: ${{ secrets.PLEASE_GATEWAY_URL }}
```

Use an Action release with register-only support (v2.4.0 or later) and a CLI
release with policy registration (v4.1.0 or later). The Job Summary lists
created, unchanged and conflicting policies. See the
[Action guide](https://github.com/please-behave/action/blob/main/docs/publishing.md#registering-policies-without-a-run).

## Bind a policy to an organization

An organization administrator binds a registered policy in the cockpit by
naming its repository, branch and directory. See
[Manage organization policies](cockpit.md#manage-organization-policies).

- A binding follows the branch. A new policy version that you register on the
  branch applies without a change to the binding.
- An organization can bind several policies, and several organizations can bind
  the same policy.
- You can bind a policy before its first registration. The cockpit then shows
  it as not registered yet.
- Binding and unbinding are recorded with the administrator and the time.

### Change or withdraw a policy

To withdraw a policy, unbind it in the cockpit. The repository that holds the
policy can instead register a new version without assignments.

Deleting or moving the file has no effect: existing registrations and bindings
stay. A moved file is a new policy source and needs its own binding. The same
holds for a policy registered on another branch.

## Organization administrators

The platform has no administrator accounts of its own. An organization
administrator is an owner of the organization on GitHub. For a personal
account, it is the account itself. Repository administrators keep their rights
for their repository only.

The [collector](github-collector.md#read-organization-owners) reads the owners
and the ledger keeps them with the time of the reading. A list older than the
[24-hour limit](cockpit.md#control-who-sees-what) grants nobody administration.
Where the collector cannot read the owners, nobody administers the organization
and nobody can bind or unbind a policy until it can.

## Bounds

The operator can override the default limits for the number of policies in a
batch, classes, assignments, stages and repositories in a list, and for the
effective assignments and bindings per owner. The
[ledger's registration contract](https://github.com/please-behave/ledger/blob/main/why/contracts/ingest/policy-registration.md)
lists the defaults. A cockpit write that reaches the binding limit fails with a
message.
