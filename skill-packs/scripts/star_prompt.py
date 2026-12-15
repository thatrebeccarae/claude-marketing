"""End-of-setup star prompt, shared by the skill-pack setup wizards.

Interactive runs ask once, with an explicit y/n and no default. A "y" stars
the repo through the GitHub CLI when it is installed and signed in; otherwise
the link is printed. Non-interactive runs (--non-interactive, CI, piped
input) print one plain line and never prompt. Nothing is ever starred
without a "y" typed by the person running the wizard.
"""

import shutil
import subprocess
import sys

REPO = "dgtldept/claude-marketing"
URL = f"https://github.com/{REPO}"

PLAIN_LINE = f"If this saves you time, a star helps others find it: {URL}"
PROMPT = (
    "New skills ship every Tuesday. Starring helps other marketers find this,\n"
    "and Watch → Releases tells you when new ones land. Star it now? [y/n] "
)
WATCH_TIP = f"Repo: {URL}  (Watch → Custom → Releases to hear about new skills)"


def _star_with_gh() -> bool:
    """Star the repo as the signed-in GitHub CLI user. False if not possible."""
    if not shutil.which("gh"):
        return False
    try:
        auth = subprocess.run(["gh", "auth", "status"], capture_output=True, timeout=10)
        if auth.returncode != 0:
            return False
        star = subprocess.run(
            ["gh", "api", "-X", "PUT", f"/user/starred/{REPO}", "--silent"],
            capture_output=True,
            timeout=15,
        )
        return star.returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def _is_interactive() -> bool:
    return sys.stdin.isatty() and sys.stdout.isatty()


def ask_for_star(non_interactive: bool = False) -> None:
    """Print the star ask at the end of a successful setup."""
    print()
    if non_interactive or not _is_interactive():
        print(PLAIN_LINE)
        print()
        return

    answer = ""
    while answer not in ("y", "yes", "n", "no"):
        try:
            answer = input(PROMPT).strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            answer = "n"

    if answer in ("y", "yes"):
        if _star_with_gh():
            print("Starred. Thank you.")
        else:
            print("Couldn't star from here (GitHub CLI not installed or not signed in).")
            print(f"Star it at {URL}")
    print(WATCH_TIP)
    print()
