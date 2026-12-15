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

[classes.production]
type = "attribute"
name = "tier"
values = ["production"]

[classes.regulated]
type = "attribute"
name = "regulated"
values = ["true"]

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

[[assignments]]
rule_set = { source = "github.com/example-org/standards", path = "sets/security", id = "security" }
classes = ["production", "regulated"]
stages = [
  { date = "2027-03-01", minimum_version = "2.0" },
  { date = "2027-06-01", minimum_version = "2.1" },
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

[Evaluate compliance](#evaluate-compliance) explains how the ledger matches
these selectors.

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

## Evaluate compliance

The ledger evaluates every repository of an owner against the policies bound
to that owner, each at its highest registered version, at the current time in
UTC. A policy that several owners bind applies to each owner's own
repositories only.

### Which repositories a class selects

- `all` selects every repository of the owner.
- An `attribute` class selects a repository when its property `name` has one
  of the listed `values`. For a multi-select property, one value in common with
  the list is enough. Comparison is exact and case-sensitive. A true/false
  property compares as the text `true` or `false`, as in the class `regulated`
  of the example.
- A `repositories` list selects the repositories it names.

Forks count only when a `repositories` list names them; `all` and `attribute`
classes skip them. Archived repositories are in no scope. While the
[collector](github-collector.md#read-custom-properties) cannot read the custom
properties of an organization, its attribute classes select nothing.

A repository in the scope of several assignments for the same Rule Set must
reach the highest minimum version in force among them: the strictest minimum
wins. Announced stages combine the same way, date by date. In the example, a
production repository of the mobile team needs `security` 2.0 from
2027-02-01 and 2.1 from 2027-06-01.

### Outcomes

The ledger evaluates every Rule Set that a stage in force requires against the
repository's newest attestation that includes `check`, the same evidence the
cockpit uses for completed Rule Sets. A bound Rule Set version is complete when
it is registered and every member rule that applies to the repository passed:

| Outcome | Meaning |
| --- | --- |
| **No evidence** | The repository has no attestation that includes `check`. |
| **Missing** | That attestation does not bind the Rule Set at `check`. |
| **Outdated** | It binds the Rule Set in a version lower than the minimum. |
| **Failing** | The version is sufficient, but the Rule Set is not complete, or the version is not registered. |
| **Met** | The version is sufficient and the Rule Set is complete. |

Each announced stage is evaluated the same way and reported as **Ready** or
**Not ready**. It is a preview: an announced stage never counts against a
repository.

### Effect on repository health

Every outcome other than **Met** for a stage in force is a policy finding. It
makes the repository's [health](cockpit.md#repository-health) **Failed**, and
**Needs attention** gives the first unmet Rule Set with its outcome as the
reason.

- The monitoring mode **Lenient** does not suppress policy findings. A
  repository cannot relax a requirement of its organization.
- **Ignored** keeps the repository out of the dashboard as before. Its page
  still shows the policy state.

### Roll out a policy

A stage whose date has already passed is in force from the moment you bind or
register it, and every repository in its scope that does not meet it turns red
at once. Roll out with an announced stage instead:

1. Add the assignment with a stage dated a few weeks ahead, register the
   policy and bind it, as described above.
2. Watch readiness for the announced stage on the
   [Policies page](cockpit.md#follow-policy-compliance) and on each
   [repository page](cockpit.md#see-what-a-policy-requires-of-a-repository).
   Teams update their Rule Set bindings while the stage is only a preview.
3. When the date arrives, the stage comes into force. Repositories that are
   not ready by then get a policy finding.
4. Raise the requirement later with a further stage on the same assignment.
   The previous stage stays in force until the new date.

## Bounds

The operator can override the default limits for the number of policies in a
batch, classes, assignments, stages and repositories in a list, and for the
effective assignments and bindings per owner. The
[ledger's registration contract](https://github.com/please-behave/ledger/blob/main/why/contracts/ingest/policy-registration.md)
lists the defaults. A cockpit write that reaches the binding limit fails with a
message.
