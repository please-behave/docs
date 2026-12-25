# Connect a repository

After this guide your rules run in CI, and the cockpit shows the state of the
repository. You need a repository on GitHub with rules in `.please/` that pass on
your machine. If you have none yet, [get started](../getting-started.md) first.

## Ask your operator

The server accepts results only from repositories it knows. Ask whoever runs it
for three things:

1. Is the repository, or its whole organization, among those the cockpit shows?
2. May the repository send results from GitHub Actions?
3. What is the address for results? It looks like `https://gateway.example.org`
   and differs from the address of the cockpit.

Operators find the settings behind these questions in
[Admit senders](https://github.com/please-behave/platform/blob/main/docs/admit-senders.md).

## Tell Please Behave that it may send

Add an empty table at the end of `.please/config.toml`:

```toml
[publish]
```

It is required for everything that sends to the server. The name of the
repository is taken from the Git remote `origin`.

## Run the rules in CI

1. In GitHub, open *Settings*, *Secrets and variables*, *Actions* and create the
   secret `PLEASE_GATEWAY_URL` with the address from your operator. An
   organization can provide it for all of its repositories.
2. Make sure at least one rule runs in CI. It has `check` in its `run_at`.
3. Save the file below as `.github/workflows/ci.yml`. Add the steps that install
   what your rules call, before the last step.
4. Commit both files and push to the main branch.

```yaml
{{#include ../../examples/workflows/ci.yml}}
```

What the workflow does:

- `id-token: write` lets GitHub confirm to the server which repository is
  sending. There is no key to store.
- Rules run for pull requests and for the main branch, but **only the main branch
  sends its result**. The run that arrives last decides the state of the
  repository, so an unfinished pull request must not send one. To see results of
  pull requests in the cockpit too, run them in a job of their own at a
  [custom checkpoint](../configuration.md#project-settings) such as `pull-request`,
  which the rules also name in `run_at`. They appear among the
  [runs](../cockpit/evidence.md#runs) and never decide the state of the repository.
- `checks-only` leaves out AI reviews. [Let AI review](let-ai-review.md#in-ci)
  shows how to run them.
- A failing rule fails the job. A failed delivery only leaves a warning in the
  summary of the job. Add `publish-required: 'true'` to make it fail as well.

If your repository imports Rule Sets, use the
[workflow for imports](share-rules.md#import-in-ci) instead.

Keep the run that decides in one job. If you split it, for example over several
systems, each job sends a run of its own, and the last to arrive decides alone.

## Check the result

Open the repository in the cockpit after CI has finished. It is **In order**, or
**To fix** with a reason. If it still says **Never set up**, see
[Nothing arrives from CI](when-something-looks-wrong.md#nothing-arrives-from-ci).

From now on every commit on the main branch needs a CI run. A commit that has
none makes the repository **Not checked** after a while. This also concerns
workflows that skip some paths.

## Make CI binding

A failing job alone does not stop a merge. In GitHub, protect the main branch and
require the job `rules` to pass.

## Send local results too

This is optional. It lets the cockpit show whether rules run
[before a push](../cockpit/repositories.md#local-checks). Local results never
count for a requirement.

1. Name the Git hooks that send, in the table `[publish]` that you added above:

   ```toml
   [publish]
   run_at = ["pre-commit", "commit-msg", "pre-push"]
   ```

2. Run `please sync`. It may add the hooks `post-commit`, `post-merge` and
   `post-rewrite`. They note which run belongs to which commit and never block.
3. Ask your operator for a key. Everybody sets it in the environment in which they
   use Git, and never in a file of the repository:

   ```sh
   export PLEASE_GATEWAY_URL=https://gateway.example.org
   export PLEASE_GATEWAY_KEY=...
   ```

A hook tries once to send. If this fails it prints a warning, the push goes on and
the result is not sent later.

## Link CI to the cockpit

This is optional. The summary of a job can link each rule and the commit to the
cockpit. Set the Actions variable `PLEASE_COCKPIT_URL` and add to the last step:

```yaml
  env:
    PLEASE_COCKPIT_URL: ${{ vars.PLEASE_COCKPIT_URL }}
  with:
    cockpit-links: 'true'
```

In a public repository everybody can read the address of your cockpit there.

## Next

- [Record releases and deployments](record-releases-and-deployments.md)
- [Share rules](share-rules.md), or import those of your organization
