# What you can rely on

This page explains how a result reaches the cockpit, what is proven on the way
and what is only claimed. It is for everybody who bases a decision on it.

## The way of a result

1. **Rules run**, on a developer's machine or in CI, and give each rule a result.
2. **A summary is sent** to the server. It names the repository, the commit, the
   rules with their versions, and the results. It holds
   [no output and no code](cockpit/access.md#what-leaves-your-machine).
3. **The server checks who sends it** and adds the time of arrival and the
   sender. A stored run is never changed. A new report is a new run.
4. **The cockpit shows it** and compares it with what is required.

The list of repositories comes from GitHub and not from the runs. Therefore the
cockpit also shows a repository that never reported anything.

## Proven or claimed

| Statement | How far it goes |
| --- | --- |
| Which repository's CI sent the run | Proven by GitHub, for runs from GitHub Actions |
| When the run arrived | Set by the server |
| Which rule ran | Proven for a result marked **Verified**, see below |
| That the rule passed or failed, and for which commit | Claimed by the CI job that sent it |
| Which repository a local run belongs to | Claimed by the sender, who is known by an API key |
| Which agent produced the run | Claimed |

Whoever can change the CI workflow of a repository can also send a wrong result.
Protect workflows as you protect code: with reviews and a protected branch.

Each page that shows evidence has a line that says who reported it, how the
sender was authenticated and how many results are verified.

## Only CI runs count

Requirements, the state of a repository and the verdict on a release rest on
runs in CI. A local run is feedback for its author. Git hooks can be skipped
with `git push --no-verify`, and a hook looks at the files in the working
directory, which can differ from what is committed. CI on a clean checkout
closes that gap.

The latest CI run decides, which is the one that arrived last. This is why the
[workflow in this book](guides/connect-a-repository.md#run-the-rules-in-ci)
sends results from the main branch only. If somebody runs CI again for an older
commit, that result decides until the next run arrives.

## Checks and AI reviews

A **check** runs a command. Its exit status is the result, and the same files
with the same tools give the same answer.

An **AI review** is a judgement. The same change can get another answer next
time, a pass is no proof, and text in the files under review can influence the
model. The cockpit marks reviews everywhere as **AI review**. An author decides
for each review whether a failure blocks or only advises.

## What verified means

A rule can be registered: the server then keeps a fingerprint of its files under
its version. A result is **Verified** when the files that ran have the same
fingerprint. Only verified results count for a requirement. Otherwise a
repository could weaken its copy of a rule and still pass.

The fingerprint covers the definition, the prompt, the reasons in `rule.yaml`,
all files that Git tracks in the directory of the rule and the
[shared files](configuration.md#shared-files) it declares.
It does not cover what surrounds the rule: tools such as a compiler or a linter,
the AI model, packages from a registry and the repository being checked.
Verified says that the right rule ran. It does not say that another run would
end the same way.

A result is **Unverified** for one of two reasons:

| The cockpit says | Cause | What helps |
| --- | --- | --- |
| Not registered | Nobody registered this version, or the command line that ran is older than the one that registered | [Register the version](guides/share-rules.md#register-the-versions), or update the command line and run again |
| Files differ | The files that ran are not the registered ones | Use the rule unchanged, or give the change a new version and register it |

Registering a version later also counts for runs that already arrived. For the
same reason an old result is always judged by the rules as registered today.

## When a Rule Set is passed in full

A Rule Set is a versioned group of rules. A CI run passes it in full when the
version is registered and every rule of the set that belongs to CI has a
verified pass. These cases are less obvious:

- An advisory review that fails does not block CI, but the set is not passed in
  full.
- A rule that the authors switched off in the set counts nowhere.
- **A rule with file triggers that did not run counts as passed, whatever the
  reason.** Usually no changed file concerned it. But the server cannot tell this
  apart from a review left out with `--checks-only` or a rule skipped after
  another one failed. The page of the run lists these rules as **Not
  triggered**.
- A rule without triggers that did not run counts as not passed.

## What a gap means

A run that never arrived leaves a gap, and the gap does not say why. CI may not
have run, or the delivery failed. An automatic delivery from a Git hook is tried
once and never repeated. The cockpit shows it, for example as **Not
checked**, and does not count it as a pass.

## How long it is kept

Records do not expire, and no request to the server deletes one. Whoever runs
the database can still remove them. Histories begin on the day the server first
recorded them. Earlier days are never filled in.
