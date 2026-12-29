#!/usr/bin/env python3
"""Build a clean worker deployment archive from pinned Git commits.

The archive contains only tracked files from the three integration commits and
uses the layout expected by the worker setup script. It refuses an archive whose
files differ from the commit's tracked file list.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

REPOS = {
    "satyrn-evals": "satyrn-evals/.worktrees/integration-agentclinic",
    "satyrn-agent": "satyrn-agent/.worktrees/integration-agentclinic",
    "ds4-py": "ds4-py/.worktrees/integration-agentclinic",
}


def _git(repo: Path, *args: str) -> bytes:
    git = shutil.which("git")
    if git is None:
        raise RuntimeError("git is not available")
    completed = subprocess.run(  # noqa: S603 - trusted local repository arguments
        [git, "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=False,
    )
    return completed.stdout


def tracked_files(repo: Path, commit: str) -> set[str]:
    raw = _git(repo, "ls-tree", "-r", "--name-only", "-z", commit)
    return {item.decode("utf-8") for item in raw.split(b"\0") if item}


def repo_archive(repo: Path, commit: str, prefix: str) -> tarfile.TarFile:
    raw = _git(repo, "archive", "--format=tar", f"--prefix={prefix}/", commit)
    return tarfile.open(fileobj=io.BytesIO(raw), mode="r:")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[2]
    )
    parser.add_argument("--evals-commit", required=True)
    parser.add_argument("--agent-commit", required=True)
    parser.add_argument("--ds4py-commit", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    commits = {
        "satyrn-evals": args.evals_commit,
        "satyrn-agent": args.agent_commit,
        "ds4-py": args.ds4py_commit,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    members: list[tuple[tarfile.TarInfo, bytes | None]] = []
    for repo_name, prefix in REPOS.items():
        repo = args.root / repo_name
        commit = commits[repo_name]
        expected = tracked_files(repo, commit)
        archive = repo_archive(repo, commit, prefix)
        seen: set[str] = set()
        with archive:
            for item in archive.getmembers():
                if item.isdir():
                    continue
                if not item.name.startswith(prefix + "/"):
                    raise ValueError(f"unexpected archive member: {item.name}")
                relative = item.name[len(prefix) + 1 :]
                seen.add(relative)
                source = archive.extractfile(item)
                if source is None:
                    raise ValueError(f"archive member is not a file: {item.name}")
                data = source.read()
                members.append((item, data))
        if seen != expected:
            missing = sorted(expected - seen)
            extra = sorted(seen - expected)
            print(
                f"{repo_name}: archive differs from git ls-tree at {commit}: "
                f"missing={missing[:5]} extra={extra[:5]}",
                file=sys.stderr,
            )
            return 1
    with tarfile.open(args.output, "w:gz") as out:
        for item, data in members:
            info = tarfile.TarInfo(item.name)
            info.mode = item.mode
            info.mtime = item.mtime
            info.uid = info.gid = 0
            info.uname = info.gname = ""
            payload = data or b""
            info.size = len(payload)
            out.addfile(info, io.BytesIO(payload))
    digest = hashlib.sha256(args.output.read_bytes()).hexdigest()
    print(f"{args.output} {args.output.stat().st_size} bytes sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
