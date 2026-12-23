# Frequent questions

## Why is my repository To fix although CI is green?

A repository is also **To fix** when a requirement of a policy is not met: a
required Rule Set is not used, is used in too old a version, or a rule of it
did not pass or is unverified. CI can succeed all the same, because policy
results block nothing. The repository page names the reason under
[Requirements](cockpit/repositories.md#requirements).

## Why is a result unverified?

The files that ran could not be matched to a registered rule: the version is not
registered, or the files differ from the registered ones. An unverified result
does not count for a requirement. See
[Why a result shows as unverified](versioning-rules.md#why-a-result-shows-as-unverified).

## Who sees my repository?

GitHub decides: everyone on the repository's list of collaborators. When an
organization gives all members access through its base permission, GitHub
includes them in that list, so they see the repository in the cockpit too.
Public repositories are also visible to collaborators of other monitored
repositories of the same owner. See
[who sees what](cockpit/operate.md#who-sees-what).

## Why does a repository say Not checked?

The cockpit cannot tell whether it is in order: no CI run was ever reported, the
newest commit has had none for too long, or the collector's list is out of date
or shows no commit. The reason is shown with the state. See
[the four states](cockpit.md#the-four-states-of-a-repository).

## What leaves my machine when a hook reports?

Only if the hook's execution point is set up to publish: a summary with the
repository, verdict and each rule's identity and status, and at `pre-push` a list
of the pushed commits. Output, findings, explanations and local paths stay on
your machine. See
[what leaves your machine](how-it-works.md#what-leaves-your-machine).

## How do I ask for an exemption?

For an exception with an end date, open a pull request that adds a waiver with a
reason to the policy repository. For a lasting one, an administrator of the
repository sets its monitoring mode. See
[request a waiver](governance-policies.md#request-review-and-retire-a-waiver)
and [monitoring modes](cockpit/repositories.md#monitoring-modes).

## What happens when the ledger is down?

Your rules run as usual, and a Git hook only warns that delivery failed; there
is no later retry. An explicit `please publish` fails with exit code 2, so CI can
publish again. The cockpit cannot show fresh data and admits no new sign-ins.
See [report hook runs](git-hooks.md#report-hook-runs) and
[diagnose a failed delivery](cli.md#diagnose-a-failed-delivery).

## How do I try it without a server?

Install the CLI and run `please init`, `please run` and `please status` in a
repository; everything stays local. See [Get started](getting-started.md). To see
the cockpit too, use the [Docker Compose example](example-setup.md).
