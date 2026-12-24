"""Put artiseon-wordpress/artiseon live on artiseon.com.   HOSTINGER_API_KEY=... python tools/deploy.py
GitHub runs this after every push that changes the theme (.github/workflows/deploy.yml).
It replaces the theme's files only. Page text, menus and enquiries live in WordPress and are not touched."""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DOMAIN, SLUG = "artiseon.com", "artiseon"
THEME = Path(__file__).resolve().parent.parent / "artiseon-wordpress" / SLUG
API = "https://developers.hostinger.com/api/hosting/"


def call(method, url, body, headers):
    req = urllib.request.Request(url, data=body, method=method, headers={"User-Agent": "artiseon-deploy/1.0", **headers})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.headers, r.read()


def api(method, path, body=None):
    headers = {"Authorization": "Bearer " + os.environ["HOSTINGER_API_KEY"], "Accept": "application/json", "Content-Type": "application/json"}
    try:
        return json.loads(call(method, API + path, None if body is None else json.dumps(body).encode(), headers)[1])
    except urllib.error.HTTPError as e:
        sys.exit(f"Hostinger refused {method} {path}: {e.code} {e.read().decode(errors='replace')[:500]}")


def main():
    if not os.environ.get("HOSTINGER_API_KEY"):
        sys.exit("HOSTINGER_API_KEY is not set. On GitHub: Settings > Secrets and variables > Actions > New repository secret.")
    files = [f for f in THEME.rglob("*") if f.is_file()]
    names = {f.relative_to(THEME).as_posix() for f in files}
    if missing := {"style.css", "functions.php", "content/site.json", "assets/css/artiseon.css"} - names:
        sys.exit(f"The theme is incomplete, nothing was deployed. Missing: {sorted(missing)}")

    site = next((s for s in api("GET", f"v1/wordpress/installations?domain={DOMAIN}") if s["domain"] == DOMAIN), None)
    if not site:
        sys.exit(f"No WordPress site for {DOMAIN} on this Hostinger account.")
    user, wp = site["username"], f"accounts/{site['username']}/wordpress/{site['id']}"
    up = api("POST", "v1/files/upload-urls", {"username": user, "domain": DOMAIN})
    auth = {"X-Auth": up["auth_key"], "X-Auth-Rest": up["rest_auth_key"], "Tus-Resumable": "1.0.0"}
    folder = f"{SLUG}-{int(time.time())}"  # Uploaded beside the live theme. Hostinger swaps it in only when it is complete.

    def upload(f):
        data = f.read_bytes()
        path = urllib.parse.quote(f"wp-content/themes/{folder}/{f.relative_to(THEME).as_posix()}")
        url = f"{up['url'].rstrip('/')}/{path}?override=true"
        for attempt in range(3):
            try:
                call("POST", url, b"", {**auth, "Upload-Length": str(len(data)), "Upload-Offset": "0"})
                done, _ = call("PATCH", url, data, {**auth, "Upload-Offset": "0", "Content-Type": "application/offset+octet-stream"})
                if int(done["Upload-Offset"]) == len(data): return
                error = "incomplete upload"
            except OSError as e:
                error = e
            time.sleep(1 + attempt)
        raise RuntimeError(f"{f.name}: {error}")

    upload(files[0])  # A wrong key or a blocked connection stops here, not after 200 failures.
    with ThreadPoolExecutor(6) as pool:
        list(pool.map(upload, files[1:]))
    print(len(files), "files uploaded")

    job = api("POST", f"v2/accounts/{user}/websites/{DOMAIN}/wordpress/themes/deploy", {"slug": SLUG, "theme_path": folder, "is_activated": True})
    for _ in range(40):
        time.sleep(3)
        state = api("GET", f"v1/jobs/{job['job_id']}")
        if state["status"] in ("succeeded", "failed"): break
    if state["status"] != "succeeded":
        sys.exit(f"Deploy did not finish: {state['status']} {state['error']}")
    if not any(t["name"] == SLUG and t["status"] == "active" for t in api("GET", f"v1/{wp}/themes")):
        sys.exit("The files were deployed, but the theme is not active. Check Appearance > Themes in WordPress.")
    api("POST", f"v1/{wp}/litespeed-cache/purge", {})
    print("Live on https://" + DOMAIN)


if __name__ == "__main__":
    main()
