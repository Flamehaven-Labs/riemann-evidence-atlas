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
    headers = {}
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
    if tomllib.loads(Path("pyproject.toml").read_text())["project"]["version"] != version:
        raise ValueError("Version mismatch")
    notes = Path(f"docs/RELEASE_V{version}.md").read_text(encoding="utf8")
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
        subprocess.run(["git", "archive", "--prefix=" + name + "/", "-o", str(target), "HEAD"], check=True)
        payload = target.read_bytes()
    print(target.name, hashlib.sha256(payload).hexdigest())
    token = os.getenv("ZENODO_TOKEN")
    if token and os.getenv("GITHUB_REF") != "refs/tags/" + tag:
        raise ValueError("Only the matching tag workflow may publish")
    if not token:
        print("::warning::Preflight only. No Zenodo credential. Nothing published.")
        return

    def write(url, body=None, method="POST"):
        return request(url, method, body, token)

    source = API + "/deposit/depositions/" + str(int(latest["id"]))
    draft = write(source + "/actions/newversion")["links"]["latest_draft"]
    if not re.fullmatch(re.escape(API) + r"/deposit/depositions/[0-9]+", draft):
        raise ValueError("Unexpected draft link")
    record = write(draft, method="GET")
    if str(record["conceptrecid"]) != SERIES or record["submitted"] or record["files"]:
        raise ValueError("Inspect the draft and its files before continuing")
    metadata = {key: old[key] for key in ("creators", "keywords", "license", "access_right")}
    metadata["license"] = metadata["license"]["id"]
    url = "https://github.com/Flamehaven-Labs/riemann-evidence-atlas/tree/" + tag
    metadata.update(upload_type="software", version=version,
                    title=notes.splitlines()[0].removeprefix("# "),
                    publication_date=datetime.date.today().isoformat(),
                    description=(
                        "<p>Riemann Evidence Atlas connects mathematical arguments to Lean proofs, "
                        "interval certificates and reproducible code. Explore how two cutoff paths "
                        "give different limits in an unfolded Fourier model.</p>"
                        '<p><a href="https://flamehaven-labs.github.io/riemann-evidence-atlas/">Research site and Cutoff Lab</a></p>'
                        "<p>" + html.escape(re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", notes.split("\n\n")[1])) + "</p>"
                        f'<p><a href="{url}">Versioned source and documentation</a></p>'),
                    related_identifiers=[dict(identifier=url, relation="isSupplementTo", scheme="url")])
    write(draft, {"metadata": metadata}, "PUT")
    uploaded = write(record["links"]["bucket"] + "/" + target.name, payload, "PUT")
    if uploaded["checksum"] != "md5:" + hashlib.md5(payload).hexdigest():
        raise ValueError("Upload checksum mismatch")
    check = write(draft, method="GET")
    if len(check["files"]) != 1 or check["metadata"]["version"] != version or str(check["conceptrecid"]) != SERIES:
        raise ValueError("Inspect draft")
    published = write(draft + "/actions/publish")
    print("Published", published["doi"])


if __name__ == "__main__":
    archive(sys.argv[1])
