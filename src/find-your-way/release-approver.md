# Release approver

You decide whether one version may go out. The cockpit shows the evidence; the
decision stays yours.

| Question | Where the answer is |
| --- | --- |
| Was this version shown to meet what is required? | [Release page](../cockpit/evidence.md#the-release-page). |
| I only have the tag. How do I find it? | [**Go to**](../cockpit.md#the-five-areas) finds the latest release of each repository; older ones are on the [Releases tab](../cockpit/evidence.md#releases). |
| What is missing or waived, and why? | [Release page](../cockpit/evidence.md#the-release-page). |
| Is the evidence for exactly this commit? | [Verdicts](../cockpit/evidence.md#releases). |
| What is proven and what only claimed? | [Trust line](../cockpit/evidence.md#the-trust-line). |
| What differs from the previous release? | [Release page](../cockpit/evidence.md#the-release-page). |
| Which releases of the last weeks are not evidenced? | [Releases tab](../cockpit/evidence.md#releases) with a period. |
| It is not ready. What has to happen? | [Commit page](../cockpit/evidence.md#the-commit-page) and [outcomes](../cockpit/policies.md#required-now). |
| What runs where now? | [Deployments](../cockpit/evidence.md#deployments). |

## Not answered by Please Behave

- Whether a release may ship: it blocks nothing and records no approval.
- Test reports and coverage are not held; see your CI.

## Your first day

1. Check that your repositories
   [record releases](../recording-releases.md).
2. Open the [Releases tab](../cockpit/evidence.md#releases).
3. Open one [release page](../cockpit/evidence.md#the-release-page) and read the
   verdict and the trust line.
