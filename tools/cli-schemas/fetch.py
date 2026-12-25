"""Fetch the schemas of the CLI release that mise.toml pins into vendor/cli-schemas/<version>."""

import io
import re
import shutil
import sys
import tarfile
import urllib.request
from pathlib import Path, PurePosixPath
from typing import TYPE_CHECKING, cast

PIN = re.compile(r'^"github:please-behave/cli" = "(\d+\.\d+\.\d+)"$', re.MULTILINE)
TARGET = Path("vendor/cli-schemas")
DIRECTORIES = ("configuration", "rule-knowledge")

if TYPE_CHECKING:
    from http.client import HTTPResponse


def main() -> int:
    pin = PIN.search(Path("mise.toml").read_text(encoding="utf-8"))
    if pin is None:
        raise ValueError("mise.toml does not pin github:please-behave/cli")
    version = pin.group(1)
    url = f"https://github.com/please-behave/cli/archive/refs/tags/v{version}.tar.gz"
    with cast("HTTPResponse", urllib.request.urlopen(url, timeout=60)) as response:
        archive = response.read()
    shutil.rmtree(TARGET, ignore_errors=True)
    contracts = PurePosixPath(f"cli-{version}/why/contracts")
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as source:
        for member in source:
            path = PurePosixPath(member.name)
            if path.parent.parent != contracts or path.parent.name not in DIRECTORIES or not path.name.endswith(".schema.json"):
                continue
            content = source.extractfile(member)
            if content is not None:
                target = TARGET / version / path.parent.name
                _ = target.mkdir(parents=True, exist_ok=True)
                _ = (target / path.name).write_bytes(content.read())
    if not (TARGET / version).is_dir():
        raise ValueError(f"The CLI archive holds no schemas in {contracts}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
