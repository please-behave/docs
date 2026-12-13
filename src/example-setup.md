# Docker Compose example

Run the gateway, ledger, cockpit, and PostgreSQL locally, then send a Git-hook
attestation and read it back from the ledger. You need Docker with the
`docker compose` plugin, Git, and [Please Behave CLI](https://github.com/please-behave/cli/releases)
3.1.0 or later on your `PATH`. The first startup downloads images. The
reporting and read steps use the local stack and synthetic credentials.
The [optional GitHub collector](#optional-github-collector) adds repository
inventory and observed heads when you supply a read-only GitHub token.

## Start the stack

```sh
git clone https://github.com/please-behave/docs.git please-behave-docs
cd please-behave-docs/compose
compose_dir=$PWD
docker compose up -d --wait
export PLEASE_GATEWAY_URL=http://127.0.0.1:8080
export PLEASE_GATEWAY_KEY="$(cat example-key.txt)"
```

Once PostgreSQL is ready, the `migrate` container applies the schema and
exits. The ledger starts after the migration succeeds. PostgreSQL and the
ledger are reachable only on the private Compose network.

PostgreSQL stores its data in the `postgres-data` volume. Before switching
PostgreSQL major versions, migrate any data you want to keep. If the example
data is disposable, [remove the volume](#stop-the-stack) before restarting
with the new version.

- The gateway uses the first published port, `http://127.0.0.1:8080`. It
  accepts attestations at `POST /v1/attestations` and serves health and
  readiness checks at `GET /healthz` and `GET /readyz`. Unrecognized paths,
  including `/`, return `404 Not Found`. The gateway associates the SHA-256
  hash of the example key with the sender `example-ci`. This stack is
  configured for API-key authentication only. Use it to report hook
  attestations. To submit CI evidence, registrations or facts, configure a
  gateway with [GitHub OIDC](cli.md#authenticate-with-github-oidc).
  Gateway v0.10.0 predates the [current API-key restrictions](gateway.md#authorize-submissions).
- The cockpit uses the second published port, `http://127.0.0.1:8081`.
  See [Optional GitHub sign-in](#optional-github-sign-in) for browser access.

## Optional GitHub collector

In `compose/`, create `.env.collector` with the scopes and credentials from
[Configure the collector](github-collector.md#configure-the-collector). For
example, replace the owner, repository and token placeholder in your local file.

```dotenv
GITHUB_COLLECTOR_SCOPES=example-team/sample-app
GITHUB_COLLECTOR_TOKEN_EXAMPLE_TEAM=replace-with-read-only-token
```

Add one token variable for each owner you include. Keep the file private and
out of version control. Compose sets the ledger URL to `http://ledger:8080`
on the private network. The collector also needs outbound access to GitHub.

```sh
docker compose --profile collector up -d --wait
docker compose --profile collector logs github-collector
```

To see the collected repositories in the dashboard, configure
[GitHub sign-in](#optional-github-sign-in) for the cockpit separately.

## Report a Git-hook attestation

In the same shell, create a temporary Git repository containing one check
and a hook delivery configuration. Use a second temporary repository as a
local push destination so the `pre-push` hook runs without a network remote.

```sh
example_repo=$(mktemp -d)
example_remote=$(mktemp -d)
git init --bare --initial-branch=main "$example_remote"
cd "$example_repo"
git init --initial-branch=main
mkdir -p .please/rules/checks/readme

cat > README.md <<'EOF'
# Example project
EOF

cat > .please/config.toml <<'EOF'
kind = "please-behave/project"
format = 2
project = "Compose example"

[publish]
run_at = ["pre-push"]
repository = "git.example.org/team/compose-example"
EOF

cat > .please/rules/checks/readme/rule.toml <<'EOF'
kind = "please-behave/rule"
format = 2
id = "repository-readme"
description = "Require a nonempty README"
run_at = ["pre-push"]

[check]
command = "test -s README.md"
EOF

please sync --yes
git add README.md .please
git -c user.name="Example Author" -c user.email="author@example.org" commit -m "Add example check"
git push "$example_remote" HEAD:refs/heads/main
```

The `pre-push` hook runs the check and sends its attestation before Git
finishes the push. The repository override supplies the reported identity.

## Read the attestation

The ledger answers a read only for repositories its viewer can see. See
[Control who sees what](cockpit.md#control-who-sees-what). The example has no
GitHub access to learn from, so give the synthetic viewer `12345` access to
the example repository with a platform sync. Return to the `compose/`
directory and run the requests from the PostgreSQL container, which shares
the ledger's private network.

```sh
cd "$compose_dir"
now=$(date -u +%Y-%m-%dT%H:%M:%SZ)
docker compose exec -T postgres wget -qO- \
  --header 'Content-Type: application/json' \
  --post-data '{"sender":"example-collector","platform":"github","host":"git.example.org","scope":"team/compose-example","completed_at":"'"$now"'","heads":[],"inventory":[{"name":"compose-example","default_branch":"main","archived":false,"fork":false,"last_activity_at":null,"access":{"coverage":"all","read_at":"'"$now"'","users":[{"id":12345,"permission":"admin","administrator":true}]}}]}' \
  http://ledger:8080/v1/facts/platform-syncs
docker compose exec -T postgres wget -qO- --header 'X-Viewer-Id: 12345' \
  http://ledger:8080/v1/attestations/latest
```

Find the summary for `git.example.org/team/compose-example`. Its `sender` is
`example-ci`. Substitute its `id` for `ATTESTATION_ID` to retrieve the
full attestation, including the `repository-readme` result.

```sh
docker compose exec -T postgres wget -qO- --header 'X-Viewer-Id: 12345' \
  http://ledger:8080/v1/attestations/ATTESTATION_ID
```

## Optional GitHub sign-in

The cockpit starts with synthetic OAuth settings. For browser sign-in you
need network access to GitHub, a GitHub OAuth app, and an HTTPS URL that
serves the cockpit. Supply the settings described in
[Configure GitHub sign-in](cockpit.md#configure-github-sign-in) for the
client ID, client secret, registered HTTPS callback URL, and cookie key.
Set those variables in your shell and run `docker compose up -d cockpit` from
`compose/` to apply them. Compose already sets the ledger URL. Open
`/sign-in` at your HTTPS URL. You can sign in when the
[collector](#optional-github-collector) has recorded your
[access](cockpit.md#control-who-sees-what).

## Stop the stack

From `compose/`, stop the stack and remove its example database volume.

```sh
docker compose --profile collector down --volumes
unset PLEASE_GATEWAY_URL PLEASE_GATEWAY_KEY
```
