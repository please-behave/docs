# Policies

This area answers what is required of whom, from when, and how much of it is met.

A **policy** makes versions of Rule Sets mandatory for groups of repositories,
each from a date. A **requirement** is one such Rule Set for one repository. How
to write a policy is described in
[Make rules mandatory](../guides/make-rules-mandatory.md).

If you see several organizations, the area starts with a comparison: how many
policies each has and how many requirements are not met. It also shows what comes
up and which exemptions are in effect across all of them. Choose an organization
to open its page.

## Required now

For each requirement in force you see the Rule Set and the lowest version it
needs, for whom and since when it applies, and how many repositories meet it.
Select a number to get the list of these repositories. The others have one of
these outcomes:

| Outcome | Meaning | What the repository does |
| --- | --- | --- |
| **Not adopted** | The latest CI run does not use the Rule Set. | [Import it](../guides/share-rules.md#import-a-rule-set). |
| **Version too old** | It uses a version below the one required. | [Raise the version](../guides/share-rules.md#take-a-new-version). |
| **Not passed in full** | The version is new enough, but a rule failed, could not run, did not run or is unverified, or the version is not registered. | Fix what the page names. [Passed in full](../evidence.md#when-a-rule-set-is-passed-in-full) has the details. |
| **No CI run** | There is nothing to judge. | [Connect the repository](../guides/connect-a-repository.md). |
| **Waived until** | A waiver excuses it until that date. | Be ready by then. |

A repository that belongs to several groups must reach the highest version that
is required of any of them.

Every outcome except **Met**, **Waived until** and **No CI run** makes the
repository **To fix**. Without a CI run it is **Not checked**.

## Coming up

Here are the requirements with a later date, and how many repositories are
**Ready** for it. Ready means that the repository would meet the requirement
today. An announced requirement never counts against anybody before its date.

Nobody runs a Rule Set on trial for you. A repository that does not use it yet is
not ready, and finds out what is missing when it
[tries it in a pull request](../guides/share-rules.md#try-it-in-a-pull-request).

## Exemptions

An exemption is either **ending**, a waiver with a date in the policy, or
**standing**, a repository whose [monitoring](repositories.md#change-how-a-repository-is-monitored)
is Lenient or Ignored. You see which ones are in effect, with reason and origin,
whether the repository is ready for the end of its waiver, which ones ended in
the last 90 days, and which waivers excuse nothing at the moment.

## Which policy applies

For each policy the page names the repository, folder and branch it comes from,
who put it into effect, and the commit of the content that applies. **Not
registered yet** means that the policy requires nothing until its
[CI registers it](../guides/make-rules-mandatory.md#register-the-policy).

It also lists the classes with the number of repositories in each. A class with 0
repositories, or a note about unknown properties, usually means that a property
is misspelled or that the server may not read the properties from GitHub.

## Bind a policy

Binding puts a policy into effect for an organization. Only an
[administrator of the organization](access.md#who-may-change-what) can do it.

1. Choose **Bind policy**.
2. Enter the repository of the policy, the branch and the folder. `.` stands for the
   root of the repository. The name alone means a repository of this organization. For
   another organization, enter `organization/repository`.
3. Confirm.

**Unbind** ends it. The dialog says first how many requirements stop applying.
The history and older statements keep what applied until then.

Several organizations can bind the same policy, for example the companies of a group.
Binding gives nobody access to a repository. People who cannot see the repository of the
policy on GitHub still see what it requires, but not its file and its registered states.
Give them read access to it, so that they can look up and discuss the policy.

## Look at a past day

**Show as of** shows which policies, requirements, classes and waivers applied at
the end of a day. Who met them on that day is in the
[statement for a period](statement.md).
