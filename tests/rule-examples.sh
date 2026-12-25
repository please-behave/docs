#!/bin/sh
set -eu

examples=$(cd examples && pwd)
fixture=$(mktemp -d)
log="$fixture/log"
trap 'rm -rf "$fixture"' EXIT

export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
export GIT_AUTHOR_NAME=example GIT_AUTHOR_EMAIL=example@example.invalid
export GIT_COMMITTER_NAME=example GIT_COMMITTER_EMAIL=example@example.invalid
export XDG_CONFIG_HOME="$fixture/config" XDG_CACHE_HOME="$fixture/cache"

fail() {
  cat "$log" >&2
  echo "$1" >&2
  exit 1
}

create_repository() {
  mkdir "$fixture/$1"
  cd "$fixture/$1"
  git init --quiet --template= --initial-branch=main
  git remote add origin "https://github.com/example-org/$1.git"
}

commit_all() {
  git add -A
  git commit --quiet --no-verify -m 'chore: add example'
}

copy_example() {
  mkdir -p "$2"
  cp -R "$examples/$1/." "$2/"
  find "$2" -name '*.example' | while read -r file; do
    mv "$file" "${file%.example}"
  done
}

echo "Validate the shared rules of the repository standards"
create_repository standards
copy_example standards .
mkdir .please
mv config.toml .please/config.toml
# CLI 4.6.1 and older register only with this table. Remove the line when mise.toml pins a later release.
printf '\n[publish]\n' >>.please/config.toml
commit_all
please register --dry-run >"$log" 2>&1 || fail "The shared rules do not validate"

echo "Validate the policy of the repository governance"
create_repository governance
copy_example governance .
commit_all
please register --dry-run >"$log" 2>&1 || fail "The policy does not validate"

echo "Run the rules of the repository shop with the imported Rule Set"
create_repository shop
please init >/dev/null
copy_example shop .please
sed -i.bak '/^imports = /d' .please/config.toml
rm .please/config.toml.bak
cat >>.please/config.toml <<'TOML'

[[imports]]
git = "../standards"
path = "sets/baseline"
ref = "main"
TOML
please trust ../standards >/dev/null
printf '# Shop\n' >README.md
commit_all
mkdir -p tools .please/adapters src
cp "$examples/adapters/dummy.py" tools/dummy-adapter.py
cp -R "$examples/adapters/dummy" .please/adapters/
please sync --yes >"$log" 2>&1 || fail "The configuration of shop does not validate"
if please run --at check >"$log" 2>&1; then
  fail "Expected the changelog rule to fail without a changelog"
fi
grep -Fq "CHANGELOG.md is missing" "$log" || please status --details >>"$log"
grep -Fq "CHANGELOG.md is missing" "$log" || fail "Expected the changelog rule to name the cause"
printf '# Changelog\n\n## 1.0.0\n' >CHANGELOG.md
please run --at check >"$log" 2>&1 || fail "Expected the rules to pass"

echo "Run the review with the dummy adapter"
printf 'print("It failed")\n' >src/app.py
commit_all
please run --at pre-push >"$log" 2>&1 || fail "Expected the advisory review not to block"
grep -Fq "ERROR   · Error messages help the user" "$log" || fail "Expected the dummy adapter to end as ERROR"
please status --details >"$log"
grep -Fq "Dummy adapter performs no AI assessment" "$log" ||
  fail "Expected the diagnostic of the dummy adapter"

echo "The example rules, policy and review work as the documentation describes"
