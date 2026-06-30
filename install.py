#!/usr/bin/env python3
"""
广告片设计制作中心 — Skill Installer
=====================================
Install workflow + genre skills into Claude Code.

Usage:
    python install.py                          # Default: install all to project-local (no-op, already there)
    python install.py --global                 # Install all to ~/.claude/skills/
    python install.py --dest <path>            # Install all to custom destination
    python install.py --select <name>          # Install a specific skill (repeatable)
    python install.py --all                    # Install all skills
    python install.py --workflow-only          # Install only the 8 workflow skills
    python install.py --genres-only            # Install only the 14 genre skills
    python install.py --list                   # List all available skills
    python install.py --help                   # Show help
"""

import os
import sys
import shutil
import platform
import argparse
from pathlib import Path

# ── Colors ──────────────────────────────────────────────────────────

class Colors:
    RED = "\033[0;31m"
    GREEN = "\033[0;32m"
    BLUE = "\033[0;34m"
    YELLOW = "\033[1;33m"
    CYAN = "\033[0;36m"
    MAGENTA = "\033[0;35m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    NC = "\033[0m"


def header(text: str) -> None:
    print(f"\n{Colors.BLUE}{'═' * 64}{Colors.NC}")
    print(f"{Colors.BLUE} {text}{Colors.NC}")
    print(f"{Colors.BLUE}{'═' * 64}{Colors.NC}\n")


def ok(text: str) -> None:
    print(f"  {Colors.GREEN}✓{Colors.NC} {text}")


def warn(text: str) -> None:
    print(f"  {Colors.YELLOW}⚠{Colors.NC} {text}")


def err(text: str) -> None:
    print(f"  {Colors.RED}✗{Colors.NC} {text}")


def info(text: str) -> None:
    print(f"  {Colors.CYAN}ℹ{Colors.NC} {text}")


# ── Skill discovery ─────────────────────────────────────────────────

def get_script_dir() -> Path:
    return Path(__file__).resolve().parent


def get_skills_root() -> Path:
    """Get the skills/ root directory."""
    root = get_script_dir() / "skills"
    if not root.is_dir():
        err(f"Skills directory not found: {root}")
        sys.exit(1)
    return root


def extract_title(skill_file: Path) -> str:
    """Extract the first H1 heading from a SKILL.md file."""
    try:
        with open(skill_file, "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("# "):
                    return line[2:].strip()
    except Exception:
        pass
    return "(untitled)"


def extract_layer(skill_dir: Path, skills_root: Path) -> str:
    """Determine if a skill is a workflow or genre skill based on its path."""
    rel = skill_dir.relative_to(skills_root)
    parts = rel.parts
    if parts[0] == "_genres":
        return "genre"
    elif parts[0] == "_shared":
        return "shared"
    return "workflow"


def discover_skills() -> list[dict]:
    """Find all skills (workflow + genre), exclude _shared resources."""
    root = get_skills_root()
    skills = []

    # Workflow skills: top-level skill directories in skills/
    for skill_dir in sorted(root.iterdir()):
        if not skill_dir.is_dir():
            continue
        if skill_dir.name.startswith("_"):
            continue  # _shared and _genres handled separately
        skill_file = skill_dir / "SKILL.md"
        if skill_file.exists():
            skills.append({
                "name": skill_dir.name,
                "path": skill_dir,
                "title": extract_title(skill_file),
                "layer": "workflow",
            })

    # Genre skills: subdirectories of _genres/
    genres_dir = root / "_genres"
    if genres_dir.is_dir():
        for skill_dir in sorted(genres_dir.iterdir()):
            if not skill_dir.is_dir():
                continue
            skill_file = skill_dir / "SKILL.md"
            if skill_file.exists():
                skills.append({
                    "name": skill_dir.name,
                    "path": skill_dir,
                    "title": extract_title(skill_file),
                    "layer": "genre",
                })

    return skills


# ── Claude skills directory detection ──────────────────────────────

def detect_global_skills_dir() -> Path:
    """Detect the user's global Claude skills directory."""
    system = platform.system()
    if system == "Darwin":
        return Path.home() / ".claude" / "skills"
    elif system == "Linux":
        return Path.home() / ".claude" / "skills"
    else:
        # Windows: %USERPROFILE%\.claude\skills
        return Path.home() / ".claude" / "skills"


def ensure_dir(path: Path) -> None:
    if path.exists():
        return
    warn(f"Directory does not exist: {path}")
    reply = input("  Create it? (y/n): ").strip().lower()
    if reply in ("y", "yes"):
        path.mkdir(parents=True, exist_ok=True)
        ok(f"Created: {path}")
    else:
        err("Cannot proceed without target directory")
        sys.exit(1)


# ── Installation ────────────────────────────────────────────────────

def install_skill(skill: dict, dest_dir: Path, force: bool = False) -> bool:
    """Copy a single skill into the destination directory."""
    target = dest_dir / skill["name"]

    if target.exists():
        if force:
            shutil.rmtree(target)
        else:
            reply = input(f"  Overwrite {skill['name']}? (y/n): ").strip().lower()
            if reply not in ("y", "yes"):
                warn(f"Skipped: {skill['name']}")
                return False
            shutil.rmtree(target)

    shutil.copytree(skill["path"], target)
    layer_label = "workflow" if skill["layer"] == "workflow" else "genre"
    ok(f"[{layer_label}] {skill['name']}")
    return True


# ── Commands ────────────────────────────────────────────────────────

def cmd_list(skills: list[dict]) -> None:
    header("广告片设计制作中心 — Skills Index")

    workflow_skills = [s for s in skills if s["layer"] == "workflow"]
    genre_skills = [s for s in skills if s["layer"] == "genre"]

    print(f"  {Colors.BOLD}工作流层 Workflow ({len(workflow_skills)}){Colors.NC}")
    for i, s in enumerate(workflow_skills, 1):
        print(f"  {Colors.CYAN}{i:2d}){Colors.NC} {Colors.MAGENTA}workflow{Colors.NC}  {s['name']:<22s} {s['title'][:48]}")
    print()

    print(f"  {Colors.BOLD}品类层 Genres ({len(genre_skills)}){Colors.NC}")
    for i, s in enumerate(genre_skills, 1):
        print(f"  {Colors.CYAN}{i:2d}){Colors.NC} {Colors.YELLOW}genre{Colors.NC}    {s['name']:<22s} {s['title'][:48]}")
    print()

    ok(f"{len(skills)} skills available ({len(workflow_skills)} workflow + {len(genre_skills)} genre)")


def filter_skills(skills: list[dict], args) -> list[dict]:
    """Apply command-line filters to the skills list."""
    selected_names = set()

    # Build the set of skills to install
    if args.select:
        # --select: install specific skills
        for name in args.select:
            selected_names.add(name)
    elif args.workflow_only:
        for s in skills:
            if s["layer"] == "workflow":
                selected_names.add(s["name"])
    elif args.genres_only:
        for s in skills:
            if s["layer"] == "genre":
                selected_names.add(s["name"])
    else:
        # Default: all skills
        for s in skills:
            selected_names.add(s["name"])

    # Filter
    filtered = [s for s in skills if s["name"] in selected_names]

    # Warn if requested skills don't exist
    found_names = {s["name"] for s in filtered}
    missing = selected_names - found_names
    if missing:
        for name in sorted(missing):
            warn(f"Skill not found: {name}")

    return filtered


def determine_dest(args) -> Path:
    """Determine the install destination."""
    if args.dest:
        return Path(args.dest).expanduser().resolve()
    if args.global_install:
        return detect_global_skills_dir()
    # Default: project-local (no-op since skills are already there)
    return get_skills_root()


def cmd_install(skills: list[dict], dest: Path, force: bool = False) -> int:
    """Install filtered skills to destination."""
    if not skills:
        err("No skills to install")
        return 0

    header(f"Installing {len(skills)} skill(s) → {dest}")

    ensure_dir(dest)

    installed = 0
    for s in skills:
        if install_skill(s, dest, force=force):
            installed += 1

    return installed


def cmd_install_interactive(skills: list[dict], dest: Path) -> int:
    """Interactive selection: let user pick skills one by one or in groups."""
    header("广告片设计制作中心 — Interactive Installer")

    for i, s in enumerate(skills, 1):
        layer_label = "W" if s["layer"] == "workflow" else "G"
        layer_color = Colors.MAGENTA if s["layer"] == "workflow" else Colors.YELLOW
        print(f"  {Colors.CYAN}{i:2d}){Colors.NC} [{layer_color}{layer_label}{Colors.NC}] {s['name']:<22s} {s['title'][:48]}")

    print(f"\n  {Colors.DIM}W = workflow, G = genre{Colors.NC}")
    print(f"  {Colors.DIM}Enter numbers (e.g. 1 3 5), 'all', 'workflow', 'genres', or 'quit'{Colors.NC}")
    sel = input("  > ").strip().lower()

    if sel == "quit":
        sys.exit(0)
    elif sel == "all":
        selected = skills
    elif sel in ("workflow", "workflows"):
        selected = [s for s in skills if s["layer"] == "workflow"]
    elif sel in ("genre", "genres"):
        selected = [s for s in skills if s["layer"] == "genre"]
    else:
        selected = []
        for token in sel.split():
            try:
                num = int(token)
                if 1 <= num <= len(skills):
                    selected.append(skills[num - 1])
                else:
                    err(f"Invalid: {num}")
            except ValueError:
                err(f"Invalid: {token}")

    return cmd_install(selected, dest)


# ── Main ────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="广告片设计制作中心 — Skill Installer",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python install.py                              # Install all to project-local (default)
  python install.py --global                     # Install all to ~/.claude/skills/
  python install.py --workflow-only              # Install only the 8 workflow skills
  python install.py --genres-only                # Install only the 14 genre skills
  python install.py --select 02-concept          # Install a specific skill
  python install.py --select 05-storyboard --select 06-audio-design
  python install.py --dest /custom/path          # Install to custom destination
  python install.py --list                       # List all available skills
  python install.py --global --force              # Overwrite existing skills without asking
        """,
    )
    parser.add_argument("--global", dest="global_install", action="store_true",
                        help="Install to global Claude skills directory (~/.claude/skills/)")
    parser.add_argument("--dest", type=str, metavar="PATH",
                        help="Install to custom destination directory")
    parser.add_argument("--select", type=str, action="append", metavar="NAME",
                        help="Install a specific skill (repeatable)")
    parser.add_argument("--all", action="store_true",
                        help="Install all skills (default behavior)")
    parser.add_argument("--workflow-only", action="store_true",
                        help="Install only the 8 workflow skills")
    parser.add_argument("--genres-only", action="store_true",
                        help="Install only the 14 genre skills")
    parser.add_argument("--list", action="store_true",
                        help="List all available skills")
    parser.add_argument("--force", action="store_true",
                        help="Overwrite existing skills without prompting")

    args = parser.parse_args()

    # Discover skills
    skills = discover_skills()
    if not skills:
        err("No skills found in skills/ directory")
        sys.exit(1)

    # --list: just show and exit
    if args.list:
        cmd_list(skills)
        return

    # Apply filters
    filtered = filter_skills(skills, args)

    # Determine destination
    dest = determine_dest(args)

    # If destination is project-local and no --force and target dirs exist, suggest global
    is_project_local = dest == get_skills_root()
    if is_project_local and not args.global_install and not args.dest:
        info("Default destination is project-local (skills/ in current directory).")
        info("Skills are already there for Claude Code to use.")
        info("Use --global to install to ~/.claude/skills/ for cross-project use.")
        info("Use --dest <path> to install to a custom location.")
        print()
        # Run interactive mode
        installed = cmd_install_interactive(skills, dest)
    else:
        installed = cmd_install(filtered, dest, force=args.force)

    print()
    if installed > 0:
        print(f"{Colors.GREEN}{Colors.BOLD}Done.{Colors.NC} {installed} skill(s) installed to: {dest}")
        print(f"{Colors.DIM}Restart Claude Code to load the new skills.{Colors.NC}")
    else:
        warn("No skills installed.")


if __name__ == "__main__":
    main()
