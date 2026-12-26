"""Fill the release and merged PR lists in README.md from the GitHub API."""
import json
import os
import re
import urllib.request

USER = "Rakshit-gen"
RELEASES = 5
MERGED = 3
QUERY = """
query($user: String!, $merged: String!) {
  user(login: $user) {
    repositories(first: 100, privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes { name latestRelease { tagName publishedAt url } }
    }
  }
  search(type: ISSUE, first: 50, query: $merged) {
    nodes { ... on PullRequest { title url mergedAt repository { name } } }
  }
}
"""


def fetch():
    merged = f"is:pr is:merged is:public author:{USER} -user:{USER} sort:updated-desc"
    body = json.dumps({"query": QUERY, "variables": {"user": USER, "merged": merged}})
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body.encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise SystemExit(result["errors"])
    return result["data"]


def escape(text):
    return re.sub(r"([\\`*_\[\]<>|])", r"\\\1", text)


def fill(readme, name, lines):
    if not lines:
        raise SystemExit(f"GitHub returned nothing for {name}, leaving README.md alone")
    block = f"<!-- {name} starts -->\n" + "\n".join(lines) + f"\n<!-- {name} ends -->"
    pattern = rf"<!-- {name} starts -->.*?<!-- {name} ends -->"
    readme, found = re.subn(pattern, lambda _: block, readme, flags=re.S)
    if found != 1:
        raise SystemExit(f"expected one {name} block in README.md, found {found}")
    return readme


def main():
    data = fetch()
    repos = [r for r in data["user"]["repositories"]["nodes"] if r["latestRelease"]]
    repos.sort(key=lambda r: r["latestRelease"]["publishedAt"], reverse=True)
    prs = sorted(data["search"]["nodes"], key=lambda p: p["mergedAt"], reverse=True)

    with open("README.md", encoding="utf-8") as f:
        readme = f.read()
    readme = fill(readme, "releases", [
        f"- [{r['name']} {r['latestRelease']['tagName']}]({r['latestRelease']['url']})"
        for r in repos[:RELEASES]
    ])
    readme = fill(readme, "merged", [
        f"- {p['repository']['name']}: [{escape(p['title'])}]({p['url']})" for p in prs[:MERGED]
    ])
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)


if __name__ == "__main__":
    main()
