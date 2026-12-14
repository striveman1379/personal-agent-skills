"""Install personal skills from a local checkout. Uses only the Python standard library."""
import argparse
import os
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def create(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as dest:
        dest.write(data)


def install_skill(source, target, args, backup):
    if target.is_symlink() or (target.exists() and not target.is_dir()):
        print("SKIP non-directory or link:", target)
        return
    if target.exists() and not args.update:
        print("SKIP existing:", target)
        return

    files = [Path("SKILL.md")]
    ui = Path("agents/openai.yaml")
    if args.target == "shared" and (source / ui).is_file():
        files.append(ui)

    changes = []
    for relative in files:
        dest = target / relative
        if dest.parent.is_symlink() or dest.is_symlink() or (dest.exists() and not dest.is_file()):
            print("SKIP non-file or link:", dest)
            return
        data = (source / relative).read_bytes()
        if not dest.exists() or data != dest.read_bytes():
            changes.append((relative, data))

    if not changes:
        print("UNCHANGED:", target)
        return
    print("UPDATE:" if target.exists() else "INSTALL:", target)
    if args.dry_run:
        return
    for relative, data in changes:
        dest = target / relative
        if dest.exists():
            create(backup / source.name / relative, dest.read_bytes())
            # Replace only the managed file, preserving unrelated local files.
            with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
                staged = Path(tmp) / dest.name
                staged.write_bytes(data)
                shutil.copymode(dest, staged)
                staged.replace(dest)
        else:
            create(dest, data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=("shared", "claude"), default="shared",
                        help="shared uses ~/.agents/skills, claude uses ~/.claude/skills")
    parser.add_argument("--eli5", action="store_true", help="include the optional eli5 skill")
    parser.add_argument("--project", type=Path, help="also add missing rules to an existing project root")
    parser.add_argument("--update", action="store_true", help="back up and update changed skill files")
    parser.add_argument("--dry-run", action="store_true", help="preview without writing any files")
    args = parser.parse_args()
    if args.project:
        args.project = args.project.expanduser().resolve()
        if not args.project.is_dir():
            parser.error("Project directory does not exist: " + str(args.project))

    home = Path.home()
    dest = home / (".agents" if args.target == "shared" else ".claude") / "skills"
    legacy = Path(os.environ.get("CODEX_HOME") or home / ".codex").expanduser() / "skills"
    backup = None
    if args.update and not args.dry_run:
        root = home / ".personal-agent-skills" / "backups"
        root.mkdir(parents=True, exist_ok=True)
        backup = Path(tempfile.mkdtemp(dir=root))

    if args.dry_run:
        print("DRY RUN - no files will be changed")
    for source in sorted((ROOT / "skills").iterdir()):
        if not (source / "SKILL.md").is_file() or (source.name == "eli5" and not args.eli5):
            continue
        target = dest / source.name
        old = legacy / source.name
        if args.target == "shared" and (old / "SKILL.md").is_file() and not target.exists():
            target = old
        install_skill(source, target, args, backup)

    if backup:
        if any(backup.iterdir()):
            print("BACKUP:", backup)
        else:
            backup.rmdir()

    if args.project:
        rules = ["AGENTS.md"]
        if args.target == "claude":
            rules.append("CLAUDE.md")
        for name in rules:
            path = args.project / name
            if path.exists() or path.is_symlink():
                print("SKIP existing project rules:", path)
            else:
                print("ADD:", path)
                if not args.dry_run:
                    create(path, (ROOT / "templates" / name).read_bytes())


if __name__ == "__main__":
    main()
