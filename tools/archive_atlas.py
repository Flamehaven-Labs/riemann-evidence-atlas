"""Archive a version tag in the existing software series only."""
import datetime
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import tomllib
import urllib.request
from pathlib import Path

API = "https://zenodo.org/api"
SERIES = "24997195"


def request(url, method="GET", data=None, token=None):
    if not url.startswith(API + "/"):
        raise ValueError("Unexpected API host")
    headers = {"User-Agent": "RiemannEvidenceAtlas/1.0 (https://github.com/Flamehaven-Labs/riemann-evidence-atlas)"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if isinstance(data, dict):
        headers["Content-Type"] = "application/json"
        data = json.dumps(data).encode()
    elif data is not None:
        headers["Content-Type"] = "application/octet-stream"
    req = urllib.request.Request(url, data, headers, method=method)
    with urllib.request.urlopen(req, timeout=120) as response:
        return json.loads(response.read() or b"{}")


def archive(tag):
    if not re.fullmatch(r"v[0-9]+[.][0-9]+[.][0-9]+", tag):
        raise ValueError("Expected vMAJOR.MINOR.PATCH")
    version = tag[1:]
    commit = subprocess.check_output(["git", "rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}"], text=True).strip()
    subprocess.run(["git", "merge-base", "--is-ancestor", commit, "origin/main"], check=True)

    def read(path):
        return subprocess.check_output(["git", "show", f"{commit}:{path}"]).decode("utf8")

    print("Archiving", tag, commit)
    if tomllib.loads(read("pyproject.toml"))["project"]["version"] != version:
        raise ValueError("Version mismatch")
    notes = read(f"docs/RELEASE_V{version}.md")
    latest = request(API + "/records/25177575/versions/latest")
    if str(latest["conceptrecid"]) != SERIES:
        raise ValueError("Wrong software series")
    old = latest["metadata"]
    previous = old["version"].removeprefix("v")
    print("Current archive", latest["doi"], previous)
    if previous == version:
        raise ValueError("Version already deposited. Check the archived commit manually.")
    if tuple(map(int, previous.split("."))) > tuple(map(int, version.split("."))):
        raise ValueError("Refusing an older version")
    name = f"riemann-evidence-atlas-{tag}"
    with tempfile.TemporaryDirectory() as folder:
        target = Path(folder) / (name + ".zip")
        subprocess.run(["git", "archive", "--prefix=" + name + "/", "-o", str(target), commit], check=True)
        payload = target.read_bytes()
    print(target.name, hashlib.sha256(payload).hexdigest())
    heading = "<h2>Version history</h2>"
    if old["description"].count(heading) != 1 or tag + " " in old["description"]:
        raise ValueError("Review the version history before archiving")
    summary = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", notes.split("\n\n")[1])
    label = notes.splitlines()[0].split(" — ", 1)[-1]
    entry = f"<ul><li><strong>{tag} — {html.escape(label)}</strong></li></ul><p>{html.escape(summary)}</p>"
    description = old["description"].replace(heading, heading + "\n" + entry)
    print(old["title"], entry)
    if os.getenv("PUBLISH") != "true":
        print("Preflight only")
        return
    token = os.getenv("ZENODO_TOKEN", "").strip()
    if token and (not token.isascii() or not token.isprintable() or " " in token):
        raise ValueError("Invalid credential format. Check for embedded whitespace.")
    if not token or os.getenv("GITHUB_REF") not in ("refs/heads/main", "refs/tags/" + tag):
        raise ValueError("Publication requires a Zenodo environment credential and approved ref")

    def write(url, body=None, method="POST"):
        return request(url, method, body, token)

    source = API + "/deposit/depositions/" + str(int(latest["id"]))
    existing = write(source, method="GET")
    pending = existing["links"].get("latest_draft")
    if pending and pending != source:
        if not re.fullmatch(re.escape(API) + r"/deposit/depositions/[0-9]+", pending):
            raise ValueError("Unexpected draft URL")
        info = write(pending, method="GET")
        print("Deposit status", info["id"], info["submitted"], info["state"], info.get("conceptrecid"), info["metadata"].get("version"), len(info["files"]))
    if (pending and pending != source) or not existing["submitted"]:
        raise ValueError("Inspect existing draft. No changes made.")
    draft = write(source + "/actions/newversion")["links"]["latest_draft"]
    if not re.fullmatch(re.escape(API) + r"/deposit/depositions/[0-9]+", draft) or draft == source:
        raise ValueError("Unexpected draft link")
    record = write(draft, method="GET")
    if str(record["conceptrecid"]) != SERIES or record["submitted"]:
        raise ValueError("Inspect the draft")
    inherited = record["files"]
    if inherited:
        prior = latest["files"]
        if (len(inherited) != 1 or len(prior) != 1
                or inherited[0]["filename"] != prior[0]["key"]
                or inherited[0]["checksum"].removeprefix("md5:") != prior[0]["checksum"].removeprefix("md5:")):
            raise ValueError("Unexpected draft files. Inspect manually.")
    metadata = {key: old[key] for key in ("creators", "keywords", "license", "access_right")}
    metadata["license"] = metadata["license"]["id"]
    url = "https://github.com/Flamehaven-Labs/riemann-evidence-atlas/tree/" + tag
    metadata.update(upload_type="software", version=version,
                    title=old["title"],
                    publication_date=datetime.date.today().isoformat(),
                    description=description,
                    related_identifiers=[dict(identifier=url, relation="isSupplementTo", scheme="url")])
    write(draft, {"metadata": metadata}, "PUT")
    uploaded = write(record["links"]["bucket"] + "/" + target.name, payload, "PUT")
    if uploaded["checksum"] != "md5:" + hashlib.md5(payload).hexdigest():
        raise ValueError("Upload checksum mismatch")
    if inherited:
        from uuid import UUID
        file_id = str(UUID(inherited[0]["id"]))
        write(draft + "/files/" + file_id, method="DELETE")
    check = write(draft, method="GET")
    def plain(value):
        return " ".join(html.unescape(re.sub("<[^>]+>", "", value)).split())

    if (check["metadata"]["title"] != old["title"]
            or plain(check["metadata"]["description"]) != plain(description)
            or check["files"][0]["filename"] != target.name
            or check["files"][0]["checksum"].removeprefix("md5:") != hashlib.md5(payload).hexdigest()):
        raise ValueError("Draft content mismatch")
    if len(check["files"]) != 1 or check["metadata"]["version"] != version or str(check["conceptrecid"]) != SERIES:
        raise ValueError("Inspect draft")
    published = write(draft + "/actions/publish")
    print("Published", published["doi"])


if __name__ == "__main__":
    archive(sys.argv[1])
