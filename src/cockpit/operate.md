# Operate the cockpit

**How do I run the cockpit, who can sign in and what does it need?**

The cockpit reads from the [ledger](../ledger.md). See the
[cockpit repository](https://github.com/please-behave/cockpit) for the container
image. Set `COCKPIT_LOG` to change the log filter, as [Logs](../logs.md)
describes. To try it locally, use the
[Docker Compose example](../example-setup.md).

## Configure GitHub sign-in

Serve the cockpit through an HTTPS reverse proxy. Register a GitHub OAuth app
with a callback at your cockpit's HTTPS origin followed by
`/sign-in/callback`, for example
`https://cockpit.example.org/sign-in/callback`.

| Required setting | Value |
| --- | --- |
| `COCKPIT_LEDGER_URL` | HTTP or HTTPS origin of the ledger, such as `https://ledger.example.org`. |
| `COCKPIT_GITHUB_CLIENT_ID` | GitHub OAuth app client ID. |
| `COCKPIT_GITHUB_CLIENT_SECRET` | GitHub OAuth app client secret. |
| `COCKPIT_GITHUB_CALLBACK_URL` | The HTTPS callback URL registered with GitHub. |
| `COCKPIT_COOKIE_KEY` | 64 random bytes encoded as 128 hex digits. Generate it with `openssl rand -hex 64` and use the same key on every instance. |

Set `COCKPIT_BIND_ADDR` if the reverse proxy needs the service to listen on
a different address than the default `127.0.0.1:8080`. The cockpit does not
start without the settings above.

## Sign-in and sessions

Sign-in asks GitHub for no permissions beyond your identity. A session lasts
eight hours. Opening a cockpit link without a session returns you to that page
after you sign in, also for links in the
[GitHub Job Summary](../guides/connect-a-repository.md#link-ci-to-the-cockpit).
**Sign out** clears the session in your browser.

## Who sees what

GitHub decides who sees what. The [collector](../github-collector.md) reads the
collaborators of every repository in its scopes, public ones included, and
the ledger derives access from them. The cockpit has no list of users of its
own. GitHub's list of collaborators includes members who have access only
through the organization's base permission, so they see the repository too.
People who only fork a repository and contribute through pull requests are not
collaborators.

- **Sign-in:** You can sign in when you are a collaborator of any monitored
  repository. Otherwise the cockpit says that the account has no access.
- **Private and internal repositories:** You see a repository when you are
  one of its collaborators.
- **Public repositories:** You see a public repository when you are a
  collaborator of it or of any other monitored repository of the same owner.
  A repository whose visibility is unknown counts as not public and is
  visible only to its collaborators.
- **Other owners:** If you have no relationship to an owner, you see nothing
  of it. Counts, lists, searches and evidence only cover what you see. Rules
  and Rule Sets are visible to everyone, but their usage only counts
  repositories you see.
- **Changes:** Only an administrator of a repository can change its
  [monitoring mode](repositories.md#change-how-a-repository-is-monitored), and only an organization
  administrator can [bind a policy](policies.md#bind-a-policy).

Access changes reach the cockpit with a delay. Granting or revoking access takes
effect after the collector's
[access refresh interval](../github-collector.md#configure-the-collector), by
default six hours, the next sync and the end of your session. Access that is no
longer refreshed stops counting after the ledger's maximum age of 24 hours.
Without access data you see nothing. Organization owners and machine accounts
with administrator rights count as administrators.

## Histories and retention in the ledger

The histories of the cockpit need no extra service, only the ledger. It has no
retention and deletes nothing, so plan the database size for runs and results
that keep growing.

History starts when the ledger first records it and is never reconstructed for
earlier time. After an upgrade, the ledger fills some summaries from stored
results in the background; until then, numbers for earlier days can be lower.
See [Ledger](../ledger.md#migrate-the-database-and-start-the-service).

## Publish rule durations

The CLI publishes the elapsed time of each rule result as `duration_ms`, in
milliseconds, with the run. The field is optional: a result without it has an
unknown duration. The gateway accepts values from 0 to 86,400,000 and forwards
them unchanged, and the ledger stores them and aggregates them per rule. The
cockpit does not show durations yet. See
[Publish a report](../cli.md#options-for-the-server).
