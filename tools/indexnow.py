"""Ping IndexNow (Bing and partners) with the pages changed in the last commit.
Run by .github/workflows/indexnow.yml after each push to main, or by hand:
  python3 tools/indexnow.py            # pages changed in the last commit
  python3 tools/indexnow.py --all      # every URL in sitemap.xml
The key file is public by design: https://www.mosesmastery.com/<key>.txt"""
import json, re, subprocess, sys, urllib.request
HOST = "www.mosesmastery.com"
KEY = "5c0937c0238693df13a4512f43c0e71b"
SKIP = {"thankyou.html", "admin.html", "account.html", "404.html"}

def url_for(path):
    if not path.endswith(".html") or path in SKIP or path.startswith(("tools/", "asset/", "node_modules/")):
        return None
    if path == "index.html": return f"https://{HOST}/"
    if path.endswith("/index.html"): return f"https://{HOST}/{path[:-10]}"
    return f"https://{HOST}/{path}"

def main():
    if "--all" in sys.argv:
        urls = re.findall(r"<loc>([^<]+)</loc>", open("sitemap.xml", encoding="utf-8").read())
    else:
        out = subprocess.run(["git", "diff", "--name-only", "HEAD~1", "HEAD"], capture_output=True, text=True).stdout.split()
        urls = [u for u in map(url_for, out) if u]
    urls = sorted(set(urls))[:10000]
    if not urls:
        print("No page changes to submit."); return
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r: print("IndexNow status", r.status, "for", len(urls), "URLs")
    except Exception as e:
        print("IndexNow request failed:", e); sys.exit(1)

if __name__ == "__main__":
    main()
