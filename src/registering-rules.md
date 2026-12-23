# Register rule and Rule Set versions

Register rule and Rule Set versions in CI from the Git repository that owns
their definitions.
Registration records the commit as provenance and gives the cockpit a reference
for [verifying published results](cli.md#how-the-cockpit-verifies-rule-results).
Keeping registration in the owner's CI ties the record to a traceable checkout
of the committed definitions. Make it a deliberate workflow step. Neither
`please run` nor Git hooks trigger registration.

You need it when results of your rules should count as verified, for example for
a requirement of a policy.

## Prepare the repository

Set an [owner-assigned version](configuration.md#rule-version) in every
`rule.toml` and commit a [rule knowledge document](https://github.com/please-behave/cli/tree/main/why/contracts/rule-knowledge)
named `rule.yaml` beside it. Commit the review prompts as well.

Registration covers every rule directory in the repository, including
disabled rules and directories outside `.please/`. Imported rules are
registered by the repositories that own their definitions. A missing version,
missing knowledge file or changes within a rule directory cause the command
to fail before sending the batch.

For each Rule Set your repository defines, declare an owner-assigned
[`version`](configuration.md#rule-sets) and commit a
[`ruleset.yaml` knowledge document](https://github.com/please-behave/cli/tree/main/why/contracts/rule-knowledge)
beside its definition. This applies to local definitions in
`.please/rulesets/<id>/ruleset.toml` and shared `ruleset.toml` files elsewhere
in the repository. The CLI checks the inputs for
both batches before sending either one. For example, a missing set version
reports `Rule Set repository is missing version` for a set with ID `repository`.

## Validate registration locally

From the root of the checkout, run:

```sh
please register --dry-run
```

The dry run prepares the same rule, Rule Set, deployment target and policy
documents as registration. It requires no gateway URL or OIDC token and sends no
requests. Both modes check the committed knowledge files against their
schemas. An invalid document returns exit status `1` and reports the file
path, rule or set ID, field and reason.

## Run registration in CI

From the checkout root of the owning repository, pass the gateway origin
on each invocation and use
[GitHub OIDC](cli.md#authenticate-with-github-oidc).

```sh
please register --gateway-url https://gateway.example.org
```

The command reports an outcome for each rule. `created` records a new
version and `unchanged` confirms the same details were already registered.
A `conflict` means the rule identity and version already exist with different
registered details. The original registration stays in place. Assign a new
version for the change, commit it and rerun CI. A conflict fails the command.

The directory path is part of a Rule's registered identity. The first
registration after a [move to format 2](configuration.md#migrate-from-format-1)
reports `created` even if you keep the Rule's ID and version.

The digest covers the rule identity, version, the parsed `rule.toml`, the
review prompt, the knowledge document, every tracked file of the rule directory
and declared shared paths. See [what verified covers](versioning-rules.md#what-verified-covers)
and [how to choose a version](versioning-rules.md#choose-a-version).
See the
[CLI registration contract](https://github.com/please-behave/cli/blob/main/why/contracts/release-facts/registration.md)
for the complete input and failure behavior.

### Rule Set outcomes

The same invocation sends the Rule Set batch after processing the rule batch.
Each set lists its members with their rule identities, versions, digests and
declared enabled states. The ledger accepts a set version only when every
member rule version is registered and its digest matches the registered digest.

For each set, the CLI reports `created` for a new registration or `unchanged`
for an existing matching registration. A `conflict` means the set version is
already registered with a different digest. Assign a new set version for the
change, commit it and rerun CI.
Moving a Rule Set into its own format 2 directory also changes its registered
identity. The first registration at the new path reports `created` once the
member versions are registered.

An `invalid_members` outcome identifies the set and lists each failing member
by ID, version and path. An unregistered version needs a rule registration.
A digest mismatch means that version is registered with different content.
Restore the registered rule definition or assign the changed rule a new
version, commit the correction and rerun CI.

The command exits with status `2` for a conflict, member failure, other invalid
local input, invalid receipt, gateway rejection, or transport failure. For a
gateway rejection or transport failure, see
[Diagnose a failed delivery](cli.md#diagnose-a-failed-delivery). See the
[CLI Rule Set registration contract](https://github.com/please-behave/cli/blob/main/why/contracts/release-facts/registration.md#rule-sets).

The same `please register` command also
[registers deployment targets](recording-deployments.md#declare-and-register-a-target)
after the Rule Sets, and then any [governance policies](governance-policies.md#register-a-policy)
committed in the repository.

## Register from GitHub Actions

Use the [Action and gateway setup](cli.md#publish-from-github-actions) with
the [registration input](https://github.com/please-behave/action/blob/main/docs/publishing.md#registering-rules-and-rule-sets).
Replace `main` with your default branch and the Action reference placeholder
with your chosen release's full commit SHA. Set the gateway origin as the
`PLEASE_GATEWAY_URL` secret.

```yaml
name: Verify and register rules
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
          version: v4.6.0
          checks-only: 'true'
          gateway-url: ${{ secrets.PLEASE_GATEWAY_URL }}
          register: 'true'
```

The Action registers after the governance run succeeds. Its Job Summary lists
`created`, `unchanged` and `conflict` outcomes. Any registration failure fails
the step.
[Attestation delivery](cli.md#publish-from-github-actions) follows its own
failure policy.
