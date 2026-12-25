# Operator

You install and run the services: gateway, ledger, GitHub collector and cockpit,
with a PostgreSQL database.

| Question | Where the answer is |
| --- | --- |
| How do I try all of it locally? | [Docker Compose example](../example-setup.md). |
| How do the parts fit together? | [How it works](../evidence.md). |
| How do senders authenticate at the gateway? | [Sender keys](../gateway.md#issue-and-rotate-sender-keys), [GitHub OIDC](../guides/connect-a-repository.md#run-the-rules-in-ci). |
| How do I set up the database? | [Migrate and start the ledger](../ledger.md#migrate-the-database-and-start-the-service). |
| How do I configure the collector and its token? | [GitHub collector](../github-collector.md#configure-the-collector). |
| How do users sign in to the cockpit? | [GitHub sign-in](../cockpit/operate.md#configure-github-sign-in). |
| Why does a user see nothing? | [Who sees what](../cockpit/operate.md#who-sees-what). |
| How do I check that a service is ready? | [Ledger](../ledger.md#check-readiness), [gateway](../gateway.md#check-ingest-and-readiness). |
| Where are the logs? | [Logs](../logs.md). |
| How do I follow one failed delivery? | [Trace a failed delivery](../logs.md#trace-one-failed-delivery). |
| How do I upgrade? | Run `ledger migrate` with the new release [before serving it](../ledger.md#migrate-the-database-and-start-the-service). |
| How large does the database get? | [Retention](../cockpit/operate.md#histories-and-retention-in-the-ledger). |

## Not answered here

- There is no combined compatibility table for upgrades. A version that one
  component needs from another is stated on the page of that feature.

## Your first day

1. Run the [Docker Compose example](../example-setup.md).
2. Set up [ledger](../ledger.md) and [gateway](../gateway.md).
3. Configure the [collector](../github-collector.md).
4. Configure [cockpit sign-in](../cockpit/operate.md#configure-github-sign-in).
5. Send a first [report from CI](../cli.md#options-for-the-server).
