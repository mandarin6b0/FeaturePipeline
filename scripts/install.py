"""Link a reviewed pair of FeaturePipeline skills into a Codex skills directory."""
import argparse
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("feature-setup", "feature")


def verify_revision(revision):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()

    commit = git("rev-parse", "--verify", "--end-of-options", revision + "^{commit}")
    paths = ["skills/" + name for name in SKILLS] + ["knowledge/README.md"]
    if git("status", "--porcelain", "--", *paths) or git("diff", "--name-only", commit, "--", *paths):
        raise SystemExit("Resolve local changes or select the reviewed version of both skills and policy.")
    for path in ("skills/feature-setup/SKILL.md", "skills/feature/SKILL.md", "knowledge/README.md"):
        if not (ROOT / path).is_file() or not git("ls-tree", "--name-only", commit, "--", path):
            raise SystemExit(f"Missing reviewed input: {path}")
    print("Source commit", commit)


def install(destination, revision):
    verify_revision(revision)
    missing = []
    for name in SKILLS:
        source = ROOT / "skills" / name
        entry = destination / name
        if entry.is_symlink() and entry.readlink() == source and entry.is_dir():
            print("Already linked", entry)
            continue
        if entry.is_symlink() or entry.exists():
            raise SystemExit(f"Conflict at {entry}. No entries changed.")
        missing.append((entry, source))
    destination.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for entry, source in missing:
            entry.symlink_to(source, target_is_directory=True)
            created.append((entry, source))
            print("Linked", entry, "->", source)
    except (OSError, KeyboardInterrupt):
        for entry, source in reversed(created):
            if entry.is_symlink() and entry.readlink() == source:
                entry.unlink()
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", help="Reviewed Git commit")
    parser.add_argument("--skills-dir", type=Path, default=Path.home() / ".codex/skills")
    args = parser.parse_args()
    try:
        install(args.skills_dir.expanduser(), args.revision)
    except (OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"Installation stopped: {error}\n")
