#!/bin/sh
if [ ! -e CHANGELOG.md ]; then
  echo "CHANGELOG.md is missing"
  exit 1
fi
grep -q '^## ' CHANGELOG.md
status=$?
if [ "$status" -eq 1 ]; then
  echo "CHANGELOG.md has no heading that starts with '## '"
fi
exit "$status"
