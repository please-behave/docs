# Illustrative My_App setup

From a macOS application's Git root, run `please init`, then copy the
`rules/checks/build/` and `rules/reviews/product/` directories into the corresponding
directories under `.please/rules/`. Rename each `rule.toml.example` to `rule.toml`.
The files carry the `.example` suffix so that this repository does not register
them as its own rules. Set `project = "My_App"` in `.please/config.toml`.
Customize the Xcode project, scheme, destination and prompt before enabling.
Run `please sync` after editing and `please run` to execute enabled rules.
Both example rules start disabled and remain validated. They run on your machine
with your permissions. The build check requires macOS and Xcode. A review needs an
[adapter profile](../../src/adapters.md).

## Optional attestation delivery

To report local feedback, follow [Report hook runs](../../src/git-hooks.md#report-hook-runs).
To send commit evidence, [publish a report from CI](../../src/cli.md#publish-a-report)
with GitHub OIDC.
