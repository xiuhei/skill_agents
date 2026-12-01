from pathlib import Path
import os
import shutil
import subprocess


WINDOWS_INSTRUCTIONS = {
    ".zcode": Path("AGENTS.md"),
    ".workbuddy": Path("rules") / "AGENTS.md",
    ".trae-cn": Path("user_rules") / "AGENTS.md",
    ".qoder": Path("AGENTS.md"),
}


def instruction_targets(home: Path) -> list[Path]:
    targets = [
        home / ".codex" / "AGENTS.md",
        home / ".dsh" / "AGENTS.md",
        home / ".gemini" / "AGENTS.md",
    ]
    if os.name == "nt":
        targets.extend(
            home / client_dir / relative
            for client_dir, relative in WINDOWS_INSTRUCTIONS.items()
            if (home / client_dir).is_dir()
        )
    return targets


def copy_instructions(source: Path, targets: list[Path]) -> None:
    for target in targets:
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)


def sync(home: Path) -> None:
    source = Path(__file__).resolve().parent
    subprocess.run(["git", "-C", str(source), "pull", "--ff-only"], check=True)
    targets = instruction_targets(home)
    copy_instructions(source / "AGENTS.md", targets)
    skills_targets = (
        home / ".agents" / "skills",
        home / ".gemini" / "config" / "skills",
    )
    for target in skills_targets:
        shutil.copytree(
            source / "skills",
            target,
            dirs_exist_ok=True,
            ignore=shutil.ignore_patterns("tmp", "*.zh.md"),
        )
    shutil.copytree(source / "tmp", source.parent / "tmp", dirs_exist_ok=True)
    for target in targets:
        print(f"Updated {target}")
    for target in skills_targets:
        print(f"Updated {target}")
    print(f"Updated {source.parent / 'tmp'}")


if __name__ == "__main__":
    sync(Path.home())
