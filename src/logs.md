# Logs

Gateway, ledger, cockpit and GitHub collector write their logs in one format,
so that you can collect them in one place and follow a request from one
component to the next. This page is for operators. Workflow authors find the
reason codes of a failed delivery in
[Diagnose a failed delivery](cli.md#diagnose-a-failed-delivery).

## Read a log line

Every component writes one JSON object per line to standard error. The
ledger writes to standard error starting with Ledger v1.4.0 and wrote to
standard output before.

```json
{"timestamp":"2026-01-01T12:00:00.000000Z","level":"INFO","message":"request completed","route":"/v1/attestations","status":201,"duration_ms":12,"target":"gateway","span":{"request_id":"0190a1b2-c3d4-7e5f-8a9b-0c1d2e3f4a5b"}}
```

| Field | Meaning |
| --- | --- |
| `timestamp` | When the line was written. |
| `level` | The [level](#choose-a-level) of the line. |
| `message` | A short lowercase phrase that says what happened. |
| `target` | Starts with the name of the component: `gateway`, `ledger`, `cockpit` or `github_collector`. |
| `span` | The unit of work that was running, such as one request. Its `request_id` is the [request ID](#follow-a-request). |

The fields of an event sit next to these at the top level of the line.

| Event field | Meaning |
| --- | --- |
| `route` | The matched route pattern, never the concrete path. |
| `status` | The status the component answered. |
| `duration_ms` | How long the work took, in milliseconds. |
| `reason` | A stable code for the case, for example `invalid_document`. Components add one to every rejection they answer. |

Logs never contain credentials, tokens, session values, submitted documents,
response bodies, query parameters or concrete identifiers from a path.

## Choose a level

| Level | Meaning |
| --- | --- |
| `error` | The component cannot do its job because of its own fault, such as a failed database write or a failed start. Act on it. |
| `warn` | Another component or GitHub misbehaves and the component keeps running, such as an unexpected status or an invalid response. The line that closes a request is `warn` when the component answered `502`, `503` or `504` because a neighbor failed. |
| `info` | One line for each completed unit of work: a start, a stop, a request, a delivery or an applied migration. A rejection that the client caused is `info` with a `reason`, because it is expected. |
| `debug` | Detail for troubleshooting. Off by default. |

The line that closes a request is `info` below status `500`, `warn` for the
neighbor failures above and `error` for any other status from `500` up. The
level `trace` is not used.

## Set the log filter

Each component reads its filter from its own environment variable. The value
uses the [tracing filter syntax](https://docs.rs/tracing-subscriber/latest/tracing_subscriber/filter/struct.EnvFilter.html):
a level such as `debug`, or directives such as `info,gateway=debug`. The
default is `info`. A value that cannot be parsed stops the component at start,
and the message names the variable.

| Variable | Component | Introduced in |
| --- | --- | --- |
| `GATEWAY_LOG` | [Gateway](gateway.md) | Gateway v1.0.1 |
| `LEDGER_LOG` | [Ledger](ledger.md), including `ledger migrate` | Ledger v1.4.0 |
| `COCKPIT_LOG` | [Cockpit](cockpit.md) | Cockpit v1.6.0 |
| `GITHUB_COLLECTOR_LOG` | [GitHub collector](github-collector.md) | GitHub collector v1.3.0 |

## Follow a request

Every HTTP request carries an ID, a UUID, in the header `X-Request-Id`. In the
logs it is the field `request_id` of the span, so every line written while the
request is handled carries it as `span.request_id`. Events do not repeat it.

| Component | Request ID |
| --- | --- |
| Gateway | Generates an ID for every request, ignores a value that the client sends, returns it in the response header `X-Request-Id` and sends it to the ledger. Available starting with Gateway v1.0.1. |
| Ledger | Uses the ID of the request when it carries exactly one valid value and generates its own otherwise. It never returns the header and never changes an answer because of it. Available starting with Ledger v1.4.0. |
| Cockpit | Generates an ID for every browser request and sends it to the ledger. Available starting with Cockpit v1.6.0. |
| GitHub collector | Generates an ID for every delivery to the ledger. Available starting with GitHub collector v1.3.0. |

The cockpit and the collector start their own chains. Their IDs do not appear
in the gateway log.

### Trace one failed delivery

1. Take the request ID from the diagnostic of the CLI, which ends with
   ` (reason=<code> request_id=<uuid>)`. See
   [Diagnose a failed delivery](cli.md#diagnose-a-failed-delivery). A transport
   failure has no request ID, because the gateway never answered.
2. Find the lines of the gateway with that ID. The line that closes the
   request shows the `route`, the `status`, the `duration_ms` and the `reason`.

   ```sh
   jq -c 'select(.span.request_id == "<uuid>")' gateway.log
   ```

3. When the reason names the ledger (`ledger_unreachable`, `ledger_timeout` or
   `ledger_unexpected_response`), run the same search on the ledger log. The
   gateway sent the same ID, so the lines of the ledger show what happened to
   the request there.

   ```sh
   jq -c 'select(.span.request_id == "<uuid>")' ledger.log
   ```

If the ledger log has no line with that ID, the request did not reach the
ledger.
