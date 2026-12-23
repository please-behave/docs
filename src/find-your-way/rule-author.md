# Rule author

You write rules, bundle them into Rule Sets and publish versions. A Rule Set is
a named, versioned group of rules that other repositories import.

| Question | Where the answer is |
| --- | --- |
| How do I write a check or a review? | [Configuration](../configuration.md#rules), [reviews](../configuration.md#reviews). |
| How do I share rules? | [External Rule Sets](../external-rule-sets.md). |
| Which version number do I choose? | [Choose a version](../versioning-rules.md#choose-a-version). |
| How do I publish, and did it arrive? | [Register versions](../registering-rules.md), then the [Rules area](../cockpit/rules.md). |
| Who uses my set, in which version? | [Rule Set page](../cockpit/rules.md#a-rule-set-page). |
| Who lags behind or is held back by a rule? | [Rule Set page](../cockpit/rules.md#a-rule-set-page). |
| Which rules fail often, never or cannot run? | [Presets of the rule list](../cockpit/rules.md#the-list). |
| Where does my rule fail? | [Rule page](../cockpit/rules.md#a-rule-page). |
| Are altered copies of my rule reporting? | [Unverified results](../cockpit/rules.md#the-list). |
| Which policies require my set? | [Required by](../cockpit/rules.md#a-rule-set-page). |
| What makes two results the same rule? | [What verified covers](../versioning-rules.md#what-verified-covers). |

## Not answered by Please Behave

- The output behind a failing result stays in the CI log or terminal of the team.
- Rules are written and tested in their repository, not in the cockpit.
- The cockpit does not show how long rules take.

## Your first day

1. [Add a check](../configuration.md#add-a-check) and run it.
2. Group rules into a [Rule Set](../configuration.md#rule-sets).
3. [Register](../registering-rules.md#register-from-github-actions) it from CI.
4. Let one repository [import it](../external-rule-sets.md#import-rule-sets).
5. Open its [Rule Set page](../cockpit/rules.md#a-rule-set-page).
