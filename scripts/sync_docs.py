
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "projects"
CONFIG = ROOT / "repositories.json"


def sync_repository(owner, repo):
    # Unique folder name, even if repo names overlap
    name = f"{owner}--{repo}"
    target = OUTPUT / name

    url = f"https://github.com/{owner}/{repo}.git"

    print(f"Processing {owner}/{repo}")

    with tempfile.TemporaryDirectory() as temp:
        source = Path(temp) / "source"

        result = subprocess.run(
            ["git", "clone", "--depth", "1", url, str(source)],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            print(f"Clone failed: {owner}/{repo}")
            return False

        docs_source = source / "docs"

        if not docs_source.is_dir():
            print(f"No docs folder: {owner}/{repo}")
            return False

        # Copy complete docs tree
        new_target = OUTPUT / f"{name}_new"

        if new_target.exists():
            shutil.rmtree(new_target)

        shutil.copytree(docs_source, new_target)

        # Preserve an existing README as project landing page
        readme = source / "README.md"

        if readme.exists():
            shutil.copy2(readme, new_target / "PROJECT_README.md")

        # Replace only after successful extraction
        if target.exists():
            shutil.rmtree(target)

        new_target.rename(target)

        print(f"Synced: {name}")
        return True


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)

    repositories = json.loads(CONFIG.read_text())

    for item in repositories:
        sync_repository(item["owner"], item["repo"])


if __name__ == "__main__":
    main()
