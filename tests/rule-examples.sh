#!/bin/sh
set -eu

examples=$(cd examples && pwd)
fixture=$(mktemp -d)
log=$(mktemp)
trap 'rm -rf "$fixture" "$log"' EXIT

export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
cd "$fixture"
git init --quiet --template= --initial-branch=main
git remote add origin https://git.example.invalid/team/my-app.git
please init >/dev/null

echo "Validate the My_App example rules"
sed -i.bak 's/^project = .*/project = "My_App"/' .please/config.toml
rm .please/config.toml.bak
cp -R "$examples/my-app/checks/build" .please/rules/checks/
cp -R "$examples/my-app/reviews/product" .please/rules/reviews/
mv .please/rules/checks/build/rule.toml.example .please/rules/checks/build/rule.toml
mv .please/rules/reviews/product/rule.toml.example .please/rules/reviews/product/rule.toml
please sync --yes

echo "Run the dummy adapter"
mkdir -p tools .please/adapters/dummy
cp "$examples/adapters/dummy.py" tools/dummy-adapter.py
cp "$examples/adapters/dummy.toml" .please/adapters/dummy/adapter.toml
sed -i.bak 's/^enabled = false/enabled = true/; s/^\[review\]/[review]\nadapter = "dummy"/' \
  .please/rules/reviews/product/rule.toml
rm .please/rules/reviews/product/rule.toml.bak
printf '# My_App\n' >README.md
git add -A
git -c user.name=example -c user.email=example@example.invalid commit --quiet --no-verify -m 'chore: add example'

echo "Check rule versions and knowledge digests offline"
please run --at pre-push --plan --json >"$log"
python3 - "$log" <<'PY'
import json
import re
import sys

with open(sys.argv[1], encoding="utf-8") as plan_file:
    plan = json.load(plan_file)
rules = {rule["id"]: rule for rule in plan["scheduled"] + plan["disabled_rules"]}
for rule_id, version in (("macos-build", "1.0.0"), ("my-app-product", "1.0")):
    metadata = rules[rule_id].get("rule_metadata", {})
    if metadata.get("version") != version or not re.fullmatch(
        r"v2:sha256:[0-9a-f]{64}", metadata.get("digest", "")
    ):
        raise SystemExit(f"{rule_id}: expected version {version} and a digest")
PY

if please run --at pre-push >"$log" 2>&1; then
  cat "$log" >&2
  echo "Expected the dummy adapter review to end as ERROR" >&2
  exit 1
fi
if ! grep -Fq "my-app-product · ERROR" "$log" ||
  ! grep -Fq "Dummy adapter performs no AI assessment" "$log"; then
  cat "$log" >&2
  exit 1
fi

echo "The example rules validate and the dummy adapter ends as ERROR"
