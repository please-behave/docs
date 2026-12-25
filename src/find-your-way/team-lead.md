# Team lead

You answer for several repositories. You want to see at a glance which ones need
work, and what is coming.

## Once a week

1. **Open the Overview** and choose **My repositories**. These are the
   repositories you can push to. The cockpit does not know teams. If your
   organization has defined [classes](../guides/make-rules-mandatory.md#choose-the-repositories),
   for example one for each team, choose the organization and then the class. The address keeps the
   choice, so you can bookmark it.
2. **Read To fix.** Each repository is named with its reason, the oldest first.
3. **Read Not checked.** Nobody knows whether these repositories are in order.
   Usually [CI does not report](../guides/connect-a-repository.md).
4. **Read Coming up.** It lists the dates on which a requirement starts or a
   waiver ends, with the number of your repositories that are not ready. The
   number leads to their names.

## Other questions

| Question | Where you find the answer |
| --- | --- |
| What is new since last week? | **What changed** on the Overview |
| What does one repository still miss for a date? | [Upcoming requirements](../cockpit/repositories.md#requirements) on its page |
| Which exceptions do we have, and when do they end? | The preset **Waived** in the [list of repositories](../cockpit/repositories.md#find-repositories) |
| Is what we would release today fully evidenced? | [The Delivery view](../cockpit/repositories.md#find-repositories) of the same list |
| Do we run the rules before we push? | [Local checks](../cockpit/repositories.md#local-checks) |
| How do we get more time? | [Grant an exemption](../guides/grant-an-exemption.md) |

## What you will not find

- Nobody tells you about a date by mail. The cockpit marks a repository that is
  not ready 30 days ahead.
- Who is responsible for a repository is not recorded. Its page links the
  CODEOWNERS file.
