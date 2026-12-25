# Rule author

You turn an expectation into a rule that a machine can judge, and you may offer it
to other repositories.

## From one rule to a set that others use

1. **Write the rule in one repository** and let it prove itself there:
   [Write rules](../guides/write-rules.md). Take a check wherever a command can
   decide. For a question of judgement, [let AI review](../guides/let-ai-review.md).
2. **Move it to a repository for shared rules** and group rules into a Rule Set:
   [Share rules](../guides/share-rules.md).
3. **Publish a version.** CI registers it, and from then on results count as
   verified.
4. **Let one repository import it** before you offer it to all.
5. **Watch how it fares**, and publish improvements as new versions.

## Once it is in use

| Question | Where you find the answer |
| --- | --- |
| Who uses my Rule Set, and in which version? | [The page of the Rule Set](../cockpit/rules.md#a-rule-set) |
| Who will not be ready for a date, and which rule holds them back? | **Coming up** on the same page |
| What did I change between two versions? | **Changes since an earlier version** on the same page |
| Which repositories run my rule, and where does it fail? | [The page of the rule](../cockpit/rules.md#a-rule) |
| Which rules fail often, never, or cannot run? | [The presets of the list](../cockpit/rules.md#the-list) |
| Why are results of my rule unverified? | [What verified means](../evidence.md#what-verified-means) |
| Which number does my change get? | [Number the versions](../guides/share-rules.md#number-the-versions) |

## What you will not find

- You see that a rule failed elsewhere, but not its output.
- How long rules take is not shown in the cockpit. `please status` shows it for
  a local run.
- A Rule Set is never run on trial against repositories that do not use it.
