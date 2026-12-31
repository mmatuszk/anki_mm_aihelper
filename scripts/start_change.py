"""Reserve the next patch version when starting work after a release."""

import json
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "manifest.json"


def git(*args):
    return subprocess.run(
        ["git", *args], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout


def main():
    manifest = MANIFEST.read_text(encoding="utf-8")
    version = json.loads(manifest)["version"]
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise SystemExit(f"Expected a major.minor.patch version, got {version!r}.")

    if f"v{version}" not in git("tag", "--merged", "HEAD", "--list", f"v{version}").splitlines():
        print(f"Keeping version {version}.")
        return

    if git("status", "--porcelain", "--", "manifest.json"):
        raise SystemExit("manifest.json has local changes. Review them before bumping the version.")

    major, minor, patch = version.split(".")
    next_version = f"{major}.{minor}.{int(patch) + 1}"
    updated, count = re.subn(
        r'("version"\s*:\s*)"' + re.escape(version) + '"',
        lambda match: f'{match[1]}"{next_version}"',
        manifest,
    )
    if count != 1 or json.loads(updated)["version"] != next_version:
        raise SystemExit("Could not locate a unique version field in manifest.json.")

    MANIFEST.write_text(updated, encoding="utf-8")
    print(f"Bumped version {version} to {next_version}.")


if __name__ == "__main__":
    main()
