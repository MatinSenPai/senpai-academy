"""Optional Academy updates. Status and weekly reminders are strictly local."""
import argparse
from datetime import date, timedelta
import hashlib
from http.client import HTTPException
from io import BytesIO
import json
from pathlib import Path
import re
import stat
import sys
import tempfile
from urllib import request
from zipfile import BadZipFile, ZipFile
import zlib

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text(encoding="ascii").strip()
PROJECT = "MatinSenPai/senpai-academy"
RELEASES = f"https://github.com/{PROJECT}/releases"


def version(value):
    if not isinstance(value, str) or not re.fullmatch(r"v(?:0|[1-9][0-9]{0,6})(?:[.](?:0|[1-9][0-9]{0,6})){2}", value):
        raise ValueError("expected a stable vX.Y.Z release")
    return tuple(map(int, value[1:].split(".")))


def fetch(url, limit):
    req = request.Request(url, headers={"User-Agent": "SenPai-Academy-updates"})
    with request.urlopen(req, timeout=15) as result:
        data = result.read(limit + 1)
    if len(data) > limit:
        raise ValueError("response too large")
    return data


def latest():
    raw = fetch(f"https://api.github.com/repos/{PROJECT}/releases/latest", 1024 * 1024)
    release = json.loads(raw)
    if not isinstance(release, dict) or release.get("draft") is not False or release.get("prerelease") is not False:
        raise ValueError("expected a published stable release")
    version(release.get("tag_name"))
    return release


def reminder(action):
    path = Path.home() / ".senpai-academy-reminder"
    if path.is_symlink() or (path.exists() and (not path.is_file() or path.stat().st_size > 64)):
        raise ValueError("unexpected reminder file")
    due = None
    if path.exists():
        line = path.read_text(encoding="ascii").strip()
        if not re.fullmatch(r"academy-weekly [0-9]{4}-[0-9]{2}-[0-9]{2}", line):
            raise ValueError("unrecognized reminder file")
        due = date.fromisoformat(line.split()[1])
    if action == "off":
        path.unlink(missing_ok=True)
        return "off"
    if action == "weekly" or (due and action == "check"):
        due = date.today() + timedelta(days=7)
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
            tmp.write(f"academy-weekly {due.isoformat()}\n".encode("ascii"))
        try:
            Path(tmp.name).replace(path)
        finally:
            Path(tmp.name).unlink(missing_ok=True)
    if due is None:
        return "off"
    return "due now" if due <= date.today() else f"next {due}"


def install(tag, parent):
    parent = parent.expanduser().resolve(strict=True)
    if not parent.is_dir() or ROOT == parent or ROOT in parent.parents:
        raise ValueError("choose a parent outside the current Academy")
    destination = parent / ("senpai-academy-" + tag)
    if destination.exists() or destination.is_symlink():
        raise ValueError("destination already exists")
    release = latest()
    if release["tag_name"] != tag:
        raise ValueError("release changed, check again before approving")
    assets = release.get("assets")
    if not isinstance(assets, list):
        raise ValueError("missing release assets")
    name = "academy-starter.zip"
    matches = [a for a in assets if isinstance(a, dict) and a.get("name") == name]
    if len(matches) != 1:
        raise ValueError("expected exactly one starter asset")
    payload = fetch(f"{RELEASES}/download/{tag}/{name}", 2 * 1024 * 1024)
    if (matches[0].get("size") != len(payload) or
            matches[0].get("digest") != "sha256:" + hashlib.sha256(payload).hexdigest()):
        raise ValueError("starter size or release digest missing or incorrect")
    files = read_starter(payload, tag)
    destination.mkdir(mode=0o700)
    try:
        for path, data in files.items():
            output = destination / path
            output.parent.mkdir(exist_ok=True, parents=True)
            with output.open("xb") as stream:
                stream.write(data)
    except OSError as exc:
        raise ValueError(f"incomplete new folder {destination}, keep using the previous version") from exc
    print(f"Installed starter in {destination}. Open it in a fresh chat.")


def read_starter(payload, tag):
    files = {}
    reserved = re.compile(r"(?:CON|AUX|PRN|NUL|COM[1-9]|LPT[1-9])", re.I)
    seen = set()
    with ZipFile(BytesIO(payload)) as archive:
        entries = archive.infolist()
        if len(entries) > 250 or sum(info.file_size for info in entries) > 8 * 1024 * 1024:
            raise ValueError("starter exceeds size limits")
        for info in entries:
            root, _, path = info.filename.partition("/")
            if (root != "senpai-academy" or path.lower() in seen or
                    not re.fullmatch(r"(?:[a-zA-Z0-9_-]+/)*[a-zA-Z0-9_-]+(?:[.][a-zA-Z0-9_-]+)*", path) or
                    not (path.endswith(".md") or path in {"LICENSE", "VERSION", "START.txt"}) or
                    any(reserved.fullmatch(part.split(".")[0]) for part in path.split("/")) or
                    stat.S_IFMT(info.external_attr >> 16) not in (0, stat.S_IFREG) or info.flag_bits & 1):
                raise ValueError("unexpected file in starter")
            seen.add(path.lower())
            data = archive.read(info)
            if not data.decode("utf-8").strip() or b"\0" in data:
                raise ValueError("expected nonempty text files")
            files[path] = data
    if not {"AGENTS.md", "README.md"} <= files.keys() or files.get("VERSION", b"").strip() != tag[1:].encode():
        raise ValueError("incomplete or mismatched starter")
    # Older starters contain the original ten cards. AIR adds one optional card.
    cards = {p for p in files if re.fullmatch("skills/[^/]+/SKILL[.]md", p)}
    cards.discard("skills/adaptive-incremental-reading/SKILL.md")
    if len(cards) != 10:
        raise ValueError("unexpected teaching skill count")
    return files


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("status", "check", "weekly", "off", "install"), default="status", nargs="?")
    parser.add_argument("--confirm", metavar="vX.Y.Z", help="explicitly approve this starter version")
    parser.add_argument("--parent", type=Path, help="existing parent for a new starter folder")
    args = parser.parse_args(argv)
    try:
        if args.action == "install":
            if not args.parent or not args.confirm or version(args.confirm) <= version("v" + VERSION):
                raise ValueError("use --confirm vX.Y.Z for a newer version and --parent DIRECTORY")
            install(args.confirm, args.parent)
        elif args.parent or args.confirm:
            raise ValueError("use --parent and --confirm with install only")
        elif args.action in ("status", "weekly", "off"):
            print(f"SenPai Academy {VERSION} | weekly reminder {reminder(args.action)}")
        elif args.action == "check":
            tag = latest()["tag_name"]
            reminder("check")
            message = "Available" if version(tag) > version("v" + VERSION) else "No newer release. Latest"
            print(f"{message} {tag} | local v{VERSION} | {RELEASES}/tag/{tag}")
        return 0
    except (OSError, ValueError, BadZipFile, NotImplementedError, RecursionError, HTTPException, zlib.error) as exc:
        print(f"Update unavailable: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
