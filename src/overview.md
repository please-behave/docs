# Please Behave

Please Behave runs the development rules that you keep in your repository, on
your machine and in CI. A rule is a command that must succeed, or a question
that an AI reviewer answers about your change. A web interface, the *cockpit*,
shows for every repository whether the reported rules passed.

## One rule, from file to cockpit

A rule that requires a README with some text, in
`.please/rules/checks/readme/rule.toml`:

```toml
kind = "please-behave/rule"
format = 2
id = "repository-readme"
name = "README present"
description = "Require a nonempty README"
run_at = ["pre-push", "check"]

[check]
command = "test -s README.md"
```

`run_at` says when the rule runs: before a Git push (`pre-push`) and in CI
(`check`). Without a README, `please run` answers in your terminal:

```text
[1/1] FAIL    · README present — Require a nonempty README · 0.0 s
  Check reported a violation; inspect captured output with please status --details

FAIL · 1 rules · 1 failed · 0.6 s · report 1
```

When CI runs the rules and sends the result, the cockpit shows the repository as
**To fix** with the reason *The latest CI run failed*. Once a CI run passes, and
nothing else that is required is open, it is **In order**.

## I want to…

| I want to… | Start here |
| --- | --- |
| make my repository pass, or understand why it does not | [Developer or team lead](find-your-way/developer.md) |
| decide which rules are mandatory, for whom and from when | [Governance owner](find-your-way/governance-owner.md) |
| write rules and share them | [Rule author](find-your-way/rule-author.md) |
| check what was verified in the past | [Auditor](find-your-way/auditor.md) |
| decide whether a version may ship | [Release approver](find-your-way/release-approver.md) |
| install and run the server components | [Operator](find-your-way/operator.md) |

## Get started

[Get started](getting-started.md) takes you to a first run in your own
repository. You need no server for it. [How it works](how-it-works.md) shows how
results reach the cockpit, and the [frequent questions](faq.md) answer what
people ask most.

The [central Why](https://github.com/please-behave/why/tree/main/why) explains
the purpose and principles behind Please Behave.
