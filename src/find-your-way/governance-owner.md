# Governance owner

You are accountable for many repositories. You decide what is mandatory, for
whom and from when, and you follow whether it happens. You do this in files that
are reviewed in Git, and you watch the result in the cockpit.

## Make something mandatory

1. **Look at where you stand.** On the Overview, count the repositories that are
   **Not checked**. A requirement can only be judged where CI reports, so
   [connect them](../guides/connect-a-repository.md) first.
2. **Choose a Rule Set.** The area [Rules](../cockpit/rules.md) shows which ones
   exist and who already uses them. If yours is missing, a
   [rule author](rule-author.md) writes and publishes it.
3. **Write a policy** with a date some weeks ahead and put it into effect:
   [Make rules mandatory](../guides/make-rules-mandatory.md).
4. **Watch who is ready.** [Coming up](../cockpit/policies.md#coming-up) shows
   for each date how many repositories would meet it today, and who would not.
5. **Decide on exceptions** before the date:
   [Grant an exemption](../guides/grant-an-exemption.md).

## Follow it

| Question | Where you find the answer |
| --- | --- |
| Does anything need me today? | [Overview](../cockpit.md#the-overview) |
| Is it getting better? | The trend on the Overview |
| Which requirement causes most of the open work? | **Most often not met** on the Overview |
| Who does not meet a requirement, and since when? | [The page of the Rule Set](../cockpit/rules.md#a-rule-set) |
| How do my organizations compare? | [Policies](../cockpit/policies.md) and the Overview |
| Who is exempt, why and until when? | [Exemptions](../cockpit/policies.md#exemptions) |
| Do teams skip their local checks? | [Local checks](../cockpit/repositories.md#local-checks) |
| How do I report upward? | [Statement for a period](../cockpit/statement.md) |

## What you will not find

- A policy cannot be tried out as a draft. A date in the future is the preview.
- A policy stops no push, release or deployment. It makes a gap visible.
- Waivers are not requested or approved in the cockpit. This happens in the pull
  request that changes the policy.
