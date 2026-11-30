"""Repo locations without machine-specific absolute paths."""
import os
import subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main_checkout():
    """Root of the main checkout. Same as REPO except in a linked worktree, where untracked
    inputs (assets/sfx/concepts) exist only in the main checkout."""
    try:
        common = subprocess.run(
            ["git", "-C", REPO, "rev-parse", "--path-format=absolute", "--git-common-dir"],
            capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return REPO
    return os.path.dirname(common)
