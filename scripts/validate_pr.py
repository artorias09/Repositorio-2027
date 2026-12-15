import re
import subprocess
import sys

BRANCH = re.compile(r"(feature|fix|docs)/[a-z0-9]+(?:-[a-z0-9]+)*")
SUBJECT = re.compile(r"(feat|fix|docs|refactor|style|chore): (\S.*)")
GENERIC = {"update", "fix", "changes", "fix stuff"}

def valid_branch(value):
    return bool(BRANCH.fullmatch(value))

def valid_subject(value):
    match = SUBJECT.fullmatch(value)
    if not match:
        return False
    desc = match.group(2)
    return desc == desc.lower() and not desc.endswith(".") and desc not in GENERIC

def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

def main():
    branch, base, head = sys.argv[1:]
    errors = []
    if not valid_branch(branch):
        errors.append("Nome de branch inválido")
    for commit in git("rev-list", "--no-merges", f"{base}..{head}").splitlines():
        subject = git("show", "-s", "--format=%s", commit)
        if not valid_subject(subject):
            errors.append(f"Commit inválido: {commit}")
    for entry in subprocess.check_output(["git", "ls-tree", "-rlz", head]).split(b"\0"):
        if not entry:
            continue
        metadata, path = entry.split(b"\t", 1)
        size = metadata.split()[-1]
        if size.isdigit() and int(size) > 50_000_000:
            errors.append(f"Arquivo acima de 50 MB: {path.decode(errors='replace')}")
    for error in errors:
        print(error)
    return bool(errors)

if __name__ == "__main__":
    sys.exit(main())
