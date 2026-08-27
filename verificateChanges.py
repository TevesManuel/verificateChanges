import os
import sys
import subprocess
import shutil


def is_git_repo(path):
    return os.path.isdir(os.path.join(path, ".git"))


def has_changes(path):
    result = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=path,
        capture_output=True,
        text=True
    )

    return bool(result.stdout.strip())


def find_repositories(root="."):
    for current_root, dirs, files in os.walk(root):
        # Si encontramos un repo, no seguimos buscando repos dentro de él
        if ".git" in dirs:
            dirs.remove(".git")
            yield current_root

            # Evita buscar repos anidados dentro de este repo
            dirs[:] = []


if __name__ == "__main__":
    remove_repos = "-R" in sys.argv

    repositories = list(find_repositories())

    if not repositories:
        print("No Git repositories found.")
        sys.exit(0)

    for repo in repositories:
        name = os.path.relpath(repo, ".")

        if has_changes(repo):
            print(f'"{name}" dir has changes.')
        elif remove_repos:
            print(f'Removing "{name}"...')
            shutil.rmtree(repo)
        else:
            print(f'"{name}" dir is clean.')
