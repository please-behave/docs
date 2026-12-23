# GitHub collector

The collector periodically inventories the GitHub repositories you configure
and samples their default-branch heads. You need it for the cockpit: without it
nobody has access to any repository there. The ledger uses the inventory to show
repositories that have never sent an attestation and the sampled heads to tell
whether check evidence has arrived for the observed commit. Archived
repositories stay in the inventory with their archive flag. The collector
skips their heads, and the [cockpit](cockpit.md) leaves them out of its states
and counts.

Run the [collector image](https://github.com/please-behave/github-collector/releases)
with outbound access to `api.github.com` and access to the ledger on the internal
network. It sends completed syncs directly to the ledger on that network.
The gateway never handles collector traffic. See the
[ledger platform-sync contract](https://github.com/please-behave/ledger/blob/main/why/contracts/ingest/platform-sync.md).
Set `GITHUB_COLLECTOR_LOG` to change the log filter, as [Logs](logs.md)
describes.

## Configure the collector

| Environment variable | Value |
| --- | --- |
| `GITHUB_COLLECTOR_SCOPES` | Comma-separated repository scopes. Use `owner/*` for all visible repositories of an owner and `owner/name` for an individual repository. You can mix scopes, such as `example-team/*,example-user/sample-app`. Names are case-insensitive. |
| `GITHUB_COLLECTOR_INTERVAL_SECONDS` | Positive polling interval in whole seconds. Defaults to `300` (five minutes). |
| `GITHUB_COLLECTOR_ACCESS_INTERVAL_SECONDS` | Positive interval in whole seconds for rereading the collaborators of each repository. Defaults to `21600` (six hours) and must not be smaller than the polling interval. The collector also reads them when it first sees a repository and after it is unarchived, and it spreads the later reads over time. |
| `GITHUB_COLLECTOR_LEDGER_URL` | Internal HTTP or HTTPS origin, such as `http://ledger:8080`. An optional trailing slash is allowed. Omit credentials, paths, queries, and fragments. |
| `GITHUB_COLLECTOR_TOKEN_<OWNER>` | Read-only GitHub credential for every scope of one owner. Uppercase the owner and replace hyphens with underscores. For example, `example-team` uses `GITHUB_COLLECTOR_TOKEN_EXAMPLE_TEAM`. |

Use a fine-grained personal access token with read-only repository permissions
**Metadata** for listing repositories and **Contents** for reading refs and
commits. Select all repositories for an owner-wide inventory or the specific
repositories you plan to cover. The collector only sees repositories visible
to the credential.

The collector also reads the collaborators of every repository in scope and
reports whether it is public. The cockpit derives
[who sees what](cockpit/operate.md#who-sees-what) from them.

- For a personal account, create the token while signed in as that account and
  select the account as resource owner. The collector checks that the credential
  belongs to the configured owner and reads its owned repositories.
- For an organization, select the organization as resource owner. Use an account
  with access to the repositories in scope, and obtain approval if the
  organization requires it for fine-grained tokens.

See [GitHub's token setup guide](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#creating-a-fine-grained-personal-access-token)
and the [collector configuration requirements](https://github.com/please-behave/github-collector/blob/main/why/requirements/REQ-0001.yaml).
To run the service locally, follow the [Docker Compose example](example-setup.md#optional-github-collector).

## Install, upgrade and troubleshoot

The collector is one container without a database and without a network port of
its own. It keeps cached answers from GitHub in memory only, so to upgrade or
restart it, replace the container. It stops cleanly on `SIGTERM`. It exits at
start when a required setting is missing or invalid, and names the variable.

The collector delivers to the ledger, so upgrade the ledger first when a new
collector feature needs a newer ledger.

| Symptom | What to check |
| --- | --- |
| The collector does not start | The message names the variable. |
| A warning for a failed GitHub read | The token of the named owner: validity, expiry and permissions. A failed owner does not stop the others. |
| `ledger delivery` with `request_failed` | The ledger URL and network. The collector delivers the same sync again. |
| `ledger delivery` with `ledger_rejected` or `ledger_unexpected_status` | The ledger log, with the [request ID](logs.md#follow-a-request). |
| The cockpit says the repository list is out of date | Whether syncs arrive within the ledger's [heartbeat limit](ledger.md#configure-the-ledger). |

When GitHub limits requests, the collector waits for the reset time GitHub names,
or at least a minute, and then continues.

## Find the CODEOWNERS file

The collector checks the default branch
of each active repository in scope for `.github/CODEOWNERS`, `CODEOWNERS`,
and `docs/CODEOWNERS` in that order.
It reads only GitHub object IDs and reports the first matching path to the
ledger. The cockpit uses that path for the
[CODEOWNERS link on the repository page](cockpit/repositories.md#the-repository-page).

The same **Contents** (read) permission used for reading refs and commits
covers these lookups.
See the [collector CODEOWNERS requirement](https://github.com/please-behave/github-collector/blob/main/why/requirements/REQ-0010.yaml).

## Read organization owners

For every `owner/*` scope the collector also reads the owners of the
organization. They are the organization administrators who
[bind governance policies](governance-policies.md#organization-administrators)
in the cockpit. For a personal account the account itself is the only
administrator.

Reading the owners of an organization needs a further permission on the
credential: the organization permission **Members** (read) for fine-grained
tokens and GitHub Apps, or the `read:org` scope for classic tokens. The
credential must be able to read concealed as well as public members. Without
the permission the collector cannot read the owners, and nobody administers the
organization. The rest of the scope still syncs. The collector rereads the
owners at the [access interval](#configure-the-collector).

## Read custom properties

For every `owner/*` scope of an organization the collector also reads the
custom property values of its repositories. Policy classes of type
[`attribute`](governance-policies.md#which-repositories-a-class-selects)
select repositories by them. A personal account has no custom properties.

Reading them needs the organization permission **Custom properties** (read)
for fine-grained tokens and GitHub Apps. A classic token needs membership in
the organization. Without the permission the properties stay unknown, attribute
classes select nothing, and the organization's
[Policies page](cockpit/policies.md) flags those classes. The
rest of the scope still syncs. The collector rereads the properties at the
[access interval](#configure-the-collector).
