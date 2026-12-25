# Record releases and deployments

Tell the server which commit a version was built from and what runs where. The
cockpit then shows for each release and deployment whether the requirements of that
day were met. Recording is only a report. It publishes nothing and stops nothing.

The repository must be [connected](connect-a-repository.md), including the table
`[publish]` in its configuration.

## Record a release

This workflow records each release that you publish on GitHub:

```yaml
{{#include ../../examples/workflows/record-release.yml}}
```

If your own workflow creates the release, add only the last step to it, after the
release was published. GitHub does not start other workflows for a release that a
workflow created with its own token.

A release is judged by the CI run of **exactly its commit**. Release a commit from
the main branch whose CI has finished, because the
[CI workflow](connect-a-repository.md#run-the-rules-in-ci) sends only those results.
If you build from release branches, let CI also send for them, but know that the
[newest run decides](../evidence.md#only-ci-runs-count) the state of the repository.

A version belongs to one commit forever. Recording it again with the same commit
changes nothing, and with another commit it is refused.

## Record a deployment

1. **Name the targets.** In the repository whose workflow deploys, add to
   `.please/config.toml`:

   ```toml
   [[targets]]
   name = "production"
   description = "The shop as customers see it"
   ```

   If the file has a line `targets = []`, delete it.
2. **Register them** with the
   [workflow that registers versions](share-rules.md#register-the-versions).
3. **Report each deployment** in the workflow that carries it out:

```yaml
{{#include ../../examples/workflows/record-deployment.yml}}
```

A target belongs to the repository that registered it, and only that repository can
report deployments to it. The software may come from another one, which you name in
`deployment-repository`. This suits a separate repository for operations.

- Give the version exactly as it was recorded for the release.
- For software without releases use `deployment-commit` with the full commit ID
  instead of `deployment-version`.
- Report a rollback in the same way, with the older version.

## When recording fails

A failure leaves a warning in the summary of the job, and the job passes. Add
`publish-required: 'true'` to make it fail. The usual reasons are:

| Message | What to do |
| --- | --- |
| Conflict | The version is recorded with another commit. Use a new version. |
| Unknown target | Register the target from this repository first. |
| No gateway URL | The secret `PLEASE_GATEWAY_URL` is missing in this repository. |

[Failed deliveries](../cli.md#when-a-delivery-fails) lists the others.

## Block a release with a rule

The verdict in the cockpit stops nothing. If a rule must hold before a release is
published, run it in the release workflow:

1. Declare a checkpoint in `.please/config.toml`. If the file already has the
   table `[execution_points]`, change it there:

   ```toml
   [execution_points]
   custom = ["release"]
   ```

   If the file already has this table, change `custom` there.

2. Add `release` to the `run_at` of the rules that must hold.
3. Run them before the step that publishes:

   ```sh
   please run --at release --checks-only
   ```

The command ends with an error if a rule fails, and the workflow stops. Results of
such a checkpoint count for no requirement.
