# Developer

You want your repository to be in order and to know quickly what to do when it is
not.

## Your repository is To fix

1. **Open the page of the repository** in the cockpit. The first sentence names
   the reason.
2. **Follow the reason.**
   - *The latest CI run failed:* open the run. It lists each rule that failed and
     links the CI log, which has the output.
   - *A Rule Set is not adopted, too old or not passed in full:* see
     [what to do for each outcome](../cockpit/policies.md#required-now).
3. **Run the same rules on your machine.** The run page names the command. For CI
   it is:

   ```sh
   please run --at check --checks-only
   ```

4. **Read the output** with `please status --details`, fix the cause and push.
   The state changes when the next CI run of the main branch arrives.

You changed nothing and it still turned red? A requirement may have started, a
waiver may have ended or a tool may have changed. **History** on the page of the
repository shows the day, and
[When something looks wrong](../guides/when-something-looks-wrong.md) has the
other cases.

## Other things you want to do

| You want to | Where |
| --- | --- |
| bring a new repository into the cockpit | [Connect a repository](../guides/connect-a-repository.md) |
| know why a rule exists | [The page of the rule](../cockpit/rules.md#a-rule) |
| know whether a rule was violated or could not run | [Failed or could not run](../cockpit/rules.md#failed-or-could-not-run) |
| see what will be required and whether you are ready | [Upcoming requirements](../cockpit/repositories.md#requirements) |
| try a new Rule Set or version first | [Try it in a pull request](../guides/share-rules.md#try-it-in-a-pull-request) |
| ask for more time or an exception | [Grant an exemption](../guides/grant-an-exemption.md) |
| add a rule for this repository only | [Write rules](../guides/write-rules.md) |
| record what you release and deploy | [Record releases and deployments](../guides/record-releases-and-deployments.md) |

## What you will not find

- The output of a rule is not in the cockpit. It is in the CI log or in your
  terminal.
- Nobody is notified when a state changes. A failing CI job is your signal.
