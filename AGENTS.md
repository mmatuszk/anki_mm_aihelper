# Versioning

At the start of an implementation task, run `python3 scripts/start_change.py` from the repository root before editing project files. Include any resulting `manifest.json` bump in the change.

The script bumps the patch version once after a tagged release. Later tasks keep the same version until it is released. Skip the script for read-only tasks, Git-only operations, and releases with an explicitly requested version.

Release tags use the format `v<version>` and point to a commit with the matching version in `manifest.json`.
