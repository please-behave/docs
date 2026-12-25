# Release approver

You decide whether a version may go out. The cockpit shows what is evidenced for
exactly this version. The decision stays with you.

## Before the release

Open the page of the commit that is to be released. **If released today** says
whether a release of this commit would be evidenced in full, which requirement is
missing and on which day the requirements change next. To get there, paste the
address of the commit on GitHub into **Go to**, or use the
[Delivery view](../cockpit/repositories.md#find-repositories) of the list.

## Judge a release

1. **Find it.** Type the repository and the version into **Go to**, for example
   `shop 2.4.0`, or paste the address of the release on GitHub.
2. **Read the verdict.** [Evidenced in full](../cockpit/evidence.md#the-verdict)
   means that every requirement of that day was met for exactly this commit, or
   waived.
3. **Look at how it came about:** which requirements were met by a waiver, who
   reported the run and how many results are verified.
4. **Compare** with the previous release, if you want to know what differs.

## Not evidenced in full: what now?

The page names each requirement that was not met. Take the step that fits:

| The page says | Step |
| --- | --- |
| **Not knowable**, no CI run is recorded for the commit | Run CI again for that commit. In GitHub, open the workflow run of the commit and choose *Re-run all jobs*. Then do the same for the newest commit, because [the last run to arrive decides](../evidence.md#only-ci-runs-count) the state of the repository. |
| **Not passed in full**, and a rule failed | Fix the cause. This gives a new commit and needs a new version. |
| **Not passed in full**, and a rule could not run | Remove the obstacle and run CI again as above. |
| **Not passed in full**, and a rule is unverified because it is not registered | Ask the owner of the Rule Set to [register the version](../guides/share-rules.md#register-the-versions). No new run is needed. |
| **Not passed in full**, and a rule is unverified because its files differ | [Use the registered rule unchanged](../evidence.md#what-verified-means). This gives a new commit and needs a new version. |
| **Version too old** or **Not adopted** | Raise or import the Rule Set. This gives a new commit and needs a new version. |
| The requirement does not fit this repository | Ask for a [waiver](../guides/grant-an-exemption.md). It counts for releases from the day it takes effect. |

The verdict follows on its own as soon as a new run or registration arrives. If you
release in spite of a gap, record the reason in your release or ticket system: the
cockpit has no field for it.

## Other questions

| Question | Where you find the answer |
| --- | --- |
| Which releases of the last weeks are not evidenced in full? | [Releases](../cockpit/evidence.md#releases), with a period |
| What runs where now, and was it evidenced? | [Deployments](../cockpit/evidence.md#deployments) |
| How far can I trust it? | [What you can rely on](../evidence.md) |

## What you will not find

- A button to approve, or a record that you did.
- A gate that stops a pipeline. If a rule must block a release, let the
  [release workflow run it](../guides/record-releases-and-deployments.md#block-a-release-with-a-rule).
