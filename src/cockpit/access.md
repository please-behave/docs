# Who sees and may change what

The cockpit has no users or roles of its own. GitHub decides, and this page says
how.

## Who sees a repository

You can sign in when you are a collaborator of at least one repository that the
server follows. GitHub counts members as collaborators who have access through a
team or through the base permission of their organization.

| Repository | Who sees it |
| --- | --- |
| Private or internal | Its collaborators |
| Public | Its collaborators, and those of any other followed repository of the same owner |

You see nothing of an owner that you have no relation to. Counts, lists and
statements contain only what you may see. Registered rules and Rule Sets are the
exception: everybody who can sign in sees them, with their prompts and reasons.

The sign-in asks GitHub only for your identity. A session ends after eight hours.

## Who may change what

| Change | Who may do it |
| --- | --- |
| [Monitoring mode](repositories.md#change-how-a-repository-is-monitored) of a repository | An administrator of the repository on GitHub |
| [Bind or unbind a policy](policies.md#bind-a-policy) | An owner of the organization on GitHub. For a personal account, the account itself. |
| Policies and waivers | Whoever may merge in the repository that holds the policy |
| Rules and Rule Sets | Whoever may merge in the repository that holds them |

Everything else in the cockpit is read-only.

## When access changes

New collaborators, removed ones and new administrators do not reach the cockpit at
once. The server reads the rights of each repository every six hours, unless your
operator chose another interval, and a session that is open keeps running until it
ends. If the server cannot read the rights for 24 hours, they no longer count and
nobody sees the repository until it can.

If you need access sooner, ask your operator, who finds the details in
[Connect GitHub](https://github.com/please-behave/platform/blob/main/docs/connect-github.md).

## Which repositories appear

Only repositories that your operator configured appear, usually whole
organizations. A new repository of such an organization appears within minutes,
also when it never reported anything. A repository outside is unknown to the
cockpit and not marked as missing. Ask your operator which owners are configured
when you need a complete list.

## What leaves your machine

Nothing, unless a result is sent. That happens in CI, or in a Git hook that the
repository [set up for it](../guides/connect-a-repository.md#send-local-results-too).

| Sent to the server | Stays where the rule ran |
| --- | --- |
| Name of the repository and the commit | Your code |
| Checkpoint, overall result, time per rule | The output of a rule |
| Name, version and fingerprint of each rule, with its result | Findings and explanations of an AI review |
| The Rule Sets in use | Local paths and environment variables |
| Agent and variant, if you set them | |
| At a push: the commits and branches being pushed | |

Registering a rule sends its definition, prompt and reasons as well. An AI review
sends parts of your code to a model. That is a separate connection, described in
[Let AI review](../guides/let-ai-review.md#what-is-sent-and-to-whom).

The server stores the name of the sender. For local results this is the name your
operator gave the key, which can identify a person or a machine.
