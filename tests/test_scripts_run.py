"""Each tool runs as a script the way the workflow runs it.

These cover the `if __name__ == "__main__"` line, which is the line that
decides whether the workflow's command does anything at all.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(script, *args, cwd=ROOT, env=None):
    return subprocess.run(
        [sys.executable, str(Path(script)), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        env=env,
    )


def test_the_page_checks_run_and_pass_on_this_repository():
    for script, expected in (
        ("tools/check_titles.py", "without a title"),
        ("tools/check_size.py", "page(s) measured"),
        ("tools/check_links.py", "link(s) checked"),
        ("tools/check_section_permalinks.py", "HTML pages checked"),
        ("tools/check_descriptions.py", "every one has its own description"),
    ):
        done = run(script)
        assert done.returncode == 0, done.stdout + done.stderr
        assert expected in done.stdout, done.stdout
