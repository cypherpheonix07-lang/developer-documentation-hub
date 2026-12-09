
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]

OUTPUT = ROOT / "docs" / "projects"

CONFIG = ROOT / "repositories.json"

# Prevent the central repository from copying itself
CENTRAL_REPO = "cypherpheonix07-lang/developer-documentation-hub"


# --------------------------------------------------
# SYNC INDIVIDUAL REPOSITORY
# --------------------------------------------------

def sync_repository(owner, repo):

    name = f"{owner}--{repo}"

    target = OUTPUT / name

    new_target = OUTPUT / f"{name}_new"

    url = f"https://github.com/{owner}/{repo}.git"

    print(f"\nProcessing: {owner}/{repo}")

    try:

        with tempfile.TemporaryDirectory() as temp:

            source = Path(temp) / "source"

            # Clone repository
            result = subprocess.run(
                [
                    "git",
                    "clone",
                    "--depth",
                    "1",
                    url,
                    str(source)
                ],
                capture_output=True,
                text=True
            )

            if result.returncode != 0:

                print(f"ERROR: Clone failed: {owner}/{repo}")

                print(result.stderr)

                return False

            # Locate documentation directory
            docs_source = source / "docs"

            if not docs_source.is_dir():

                print(f"WARNING: No docs folder: {owner}/{repo}")

                return False

            # Clean previous temporary copy
            if new_target.exists():

                shutil.rmtree(new_target)

            # Copy entire docs folder recursively
            shutil.copytree(
                docs_source,
                new_target
            )

            # Copy root README if available
            readme = source / "README.md"

            if readme.exists():

                shutil.copy2(
                    readme,
                    new_target / "PROJECT_README.md"
                )

            # Replace existing documentation only
            # after the new copy succeeds
            if target.exists():

                shutil.rmtree(target)

            new_target.rename(target)

            print(f"SUCCESS: Synced {owner}/{repo}")

            return True

    except Exception as error:

        print(f"ERROR processing {owner}/{repo}: {error}")

        if new_target.exists():

            shutil.rmtree(new_target)

        return False


# --------------------------------------------------
# GENERATE PROJECT INDEX
# --------------------------------------------------

def generate_index(successful):

    index_file = OUTPUT / "index.md"

    lines = [
        "# All Projects",
        "",
        "Centralized documentation for all GitHub projects.",
        "",
        f"Total successfully synchronized projects: {len(successful)}",
        "",
        "## Available Projects",
        ""
    ]

    for item in successful:

        owner = item["owner"]

        repo = item["repo"]

        folder = f"{owner}--{repo}"

        lines.append(
            f"- [{repo}]({folder}/)"
            f" — [GitHub](https://github.com/{owner}/{repo})"
        )

    index_file.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    print("\nProject index generated.")


# --------------------------------------------------
# MAIN SYNCHRONIZATION
# --------------------------------------------------

def main():

    print("=" * 60)

    print("DOCUMENTATION SYNCHRONIZATION STARTED")

    print("=" * 60)

    OUTPUT.mkdir(
        parents=True,
        exist_ok=True
    )

    # Read repository configuration
    with CONFIG.open(
        "r",
        encoding="utf-8"
    ) as file:

        repositories = json.load(file)

    # Exclude central repository
    repositories = [
        item for item in repositories
        if f"{item['owner']}/{item['repo']}" != CENTRAL_REPO
    ]

    # Expected project folders
    expected = {
        f"{item['owner']}--{item['repo']}"
        for item in repositories
    }

    successful = []

    failed = []

    # Synchronize repositories
    for item in repositories:

        owner = item["owner"]

        repo = item["repo"]

        result = sync_repository(
            owner,
            repo
        )

        if result:

            successful.append(item)

        else:

            failed.append(f"{owner}/{repo}")

    # Remove stale folders only when they are not
    # part of the configured repositories.
    # Preserve folders for repositories that failed.
    failed_folders = {
        f"{repo.split('/')[0]}--{repo.split('/')[1]}"
        for repo in failed
    }

    for folder in OUTPUT.iterdir():

        if not folder.is_dir():

            continue

        if folder.name.endswith("_new"):

            shutil.rmtree(folder)

            continue

        if (
            folder.name not in expected
            and folder.name not in failed_folders
        ):

            print(f"Removing stale folder: {folder.name}")

            shutil.rmtree(folder)

    # Generate navigation index
    generate_index(successful)

    # Summary
    print("\n" + "=" * 60)

    print("SYNCHRONIZATION SUMMARY")

    print("=" * 60)

    print(f"Total configured: {len(repositories)}")

    print(f"Successful: {len(successful)}")

    print(f"Failed: {len(failed)}")

    if failed:

        print("\nFailed repositories:")

        for repo in failed:

            print(f"- {repo}")

    print("\nSynchronization completed.")

    # Fail workflow if any repository failed
    if failed:

        raise SystemExit(1)


# --------------------------------------------------
# ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":

    main()
