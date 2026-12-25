# Let AI review

A review is a rule that an AI model answers. Use it for questions that no command
can decide, such as whether an error message helps the user.

Decide beforehand whether you can accept three things. Reviews send parts of your
code to a model, they cost money or quota, and their answers can be wrong or
change from one run to the next.

## Get an adapter

Please Behave ships no connection to a model. You need an **adapter**, a program
that hands the question to the model you use and returns the answer. Write one,
or take over one that your organization shares. The
[protocol](#write-an-adapter) is small.

To see the way a review takes without any model, use the
[dummy adapter](https://github.com/please-behave/docs/tree/main/examples/adapters).
It never judges, so each review ends as could not run. Copy `dummy.py` to
`tools/dummy-adapter.py` and save this as `.please/adapters/dummy/adapter.toml`:

```toml
kind = "please-behave/adapter"
format = 2
command = "python3"
args = ["tools/dummy-adapter.py"]
timeout_seconds = 10
```

The name of the directory, `dummy`, is the name of the adapter.

## Write a review

A review is a directory in `.please/rules/reviews/` with two files. `rule.toml`:

```toml
{{#include ../../examples/shop/rules/reviews/error-messages/rule.toml.example}}
```

`prompt.md`:

```markdown
{{#include ../../examples/shop/rules/reviews/error-messages/prompt.md}}
```

- **`changed_files`** starts the review only when a matching file changed, and
  only those files are reviewed. Without it, any change starts the review.
- **`blocking = false`** makes it advisory: a failure is shown and stops nothing.
  Begin this way, and make it blocking once you trust it.
- **Say in the prompt when to fail** and what to ignore. A vague prompt gives
  changing answers.
- **Give context** if the model needs a document to judge, with
  [`[[review.context]]`](../configuration.md#reviews).

Run it:

```sh
please sync
please run --plan
please run
```

The plan shows which reviews would run and how much text they would send. Reviews
start only when all checks passed, so a broken build costs no model call.
`please run --checks-only` leaves reviews out.

## In CI

Add `check` to the `run_at` of each review that is to run in CI.

A review compares a change with an earlier commit, so CI needs the history and
the credentials of the adapter. Compared with the
[workflow for checks](connect-a-repository.md#run-the-rules-in-ci), fetch the
whole history, leave out `checks-only` and pass the variables your adapter needs:

```yaml
- uses: actions/checkout@v7
  with:
    fetch-depth: 0
    persist-credentials: false
- uses: please-behave/action@v2.5.0
  env:
    QUALITY_API_KEY: ${{ secrets.QUALITY_API_KEY }}
  with:
    version: ...
    gateway-url: ...
```

In your workflow, replace each version with the pinned one from the workflow for
checks. The Action finds the commit to compare with. GitHub gives no secrets to
pull requests from forks, so blocking reviews fail there.

If a shared Rule Set is mandatory and contains reviews, CI must run them. A review
without a trigger that was left out keeps the
[set from being passed in full](../evidence.md#when-a-rule-set-is-passed-in-full).

## What is sent and to whom

The adapter receives, for each review:

- the prompt and the documents you named as context
- the names of the changed files in its scope, and their current content. Turn the
  content off with `include_content = false`.
- the difference to the earlier commit, if you set `include_change_set = true`
- at `commit-msg`, the commit message
- a file with facts about the Git state and the changes

Where this goes is decided by the adapter: to a provider on the Internet or to a
model on your own machine. The adapter runs with your rights and can read more than
it was given. Ask who wrote it, what it sends and what the provider keeps. Nothing
of this passes through the Please Behave server, which only learns the result.

## What it costs

Please Behave estimates no costs. The plan names the number of calls, one for each
review, and the size of the text. After a run `please status --details` shows the
tokens, if the adapter reports them. The bill comes from your provider. Triggers
and narrow patterns lower it most.

## How reliable it is

Please Behave checks that an answer has the right form and that the files and lines
it cites exist. It cannot check that the judgement is right. A model that cannot
decide should answer with a failure. A provider that does not answer gives **Could
not run**, and nothing is tried again unless the adapter does so.

## Write an adapter

For each review Please Behave starts the adapter once, writes one JSON document to
its standard input and reads the exit status:

| Exit status | Result |
| --- | --- |
| 0 | Passed, if standard output holds a valid answer |
| 1 | Failed, if standard output holds a valid answer |
| anything else | Could not run. Explain why on standard error. |

This is a valid answer. `protocol_version` repeats the value of the request:

```json
{
  "protocol_version": 1,
  "reason": "One message does not say what to do next.",
  "findings": [
    { "message": "Name the allowed formats.", "path": "src/upload.rs", "line": 42 }
  ]
}
```

Start from the dummy adapter. The most useful field of the request is `prompt`, which
holds the instructions, your question and the prepared files as one text.
`response_schema` describes the answer the model has to give. The exact definitions
are in the repository of the command line:
[call](https://github.com/please-behave/cli/blob/main/why/contracts/adapter/invocation.md),
[request](https://github.com/please-behave/cli/blob/main/why/contracts/adapter/request.md) and
[response](https://github.com/please-behave/cli/blob/main/why/contracts/adapter/response.md).

Keep credentials in the environment and list their names, never their values, in
the [adapter file](../configuration.md#adapters). Never print them: the error output
of an adapter is kept in the local report.
