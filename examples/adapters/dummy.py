"""Protocol demonstration only: ends as ERROR because it performs no real assessment.

A real adapter exits 0 (PASS) or 1 (FAIL) after printing one response JSON object
with the request protocol_version (1), a one-line reason and findings. Any other exit status is ERROR.
"""

import json
import sys
from typing import cast

request = cast("dict[str, object]", json.load(sys.stdin))
version = request.get("protocol_version")
if type(version) is not int or version != 1:
    message = "Unsupported adapter protocol"
    raise SystemExit(message)
print("Dummy adapter performs no AI assessment", file=sys.stderr)
sys.exit(2)
