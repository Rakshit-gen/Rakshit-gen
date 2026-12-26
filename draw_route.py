"""Draw a car taking the fastest route across my recent GitHub contributions.

Dijkstra runs from six months ago to today. Busy days are cheap to cross and
quiet days are expensive. Writes dist/route-light.svg and dist/route-dark.svg.
"""
import heapq
import json
import os
import urllib.request

USER = "Rakshit-gen"
QUERY = """
query($user: String!) {
  user(login: $user) {
    contributionsCollection {
      contributionCalendar { weeks { contributionDays { weekday date contributionLevel } } }
    }
  }
}
"""
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
COST = [40, 9, 4, 2, 1]
WEEKS = 26
STEP, SIZE, LEFT, TOP = 16, 12, 18, 34
SEARCH, CYCLE = 4.0, 13.0  # seconds
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
THEMES = {
    "light": dict(levels=["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"],
                  wave="#54aeff", route="#e5534b", halo="#ffffff", text="#59636e", glass="#ffffff"),
    "dark": dict(levels=["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"],
                 wave="#388bfd", route="#ff7b72", halo="#0d1117", text="#9198a1", glass="#0d1117"),
}


def fetch_weeks():
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"user": USER}}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise SystemExit(result["errors"])
    calendar = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return [week["contributionDays"] for week in calendar["weeks"][-WEEKS:]]


def dijkstra(level, start, end):
    dist, previous, done = {start: 0}, {}, set()
    queue = [(0, start)]
    while queue:
        d, cell = heapq.heappop(queue)
        if cell in done:
            continue
        done.add(cell)
        if cell == end:
            break
        x, y = cell
        for nxt in ((x + 1, y), (x, y + 1), (x, y - 1), (x - 1, y)):
            if nxt in level and d + COST[level[nxt]] < dist.get(nxt, float("inf")):
                dist[nxt] = d + COST[level[nxt]]
                previous[nxt] = cell
                heapq.heappush(queue, (dist[nxt], nxt))
    route = [end]
    while route[-1] != start:
        route.append(previous[route[-1]])
    return route[::-1], {cell: dist[cell] for cell in done}


def center(cell):
    return LEFT + cell[0] * STEP + SIZE // 2, TOP + cell[1] * STEP + SIZE // 2


def draw(weeks, level, route, reached, theme):
    width, height = LEFT * 2 + len(weeks) * STEP - (STEP - SIZE), TOP + 7 * STEP + 10
    line = "M" + "L".join(f"{x} {y}" for x, y in map(center, route))
    fills = "".join(f".l{i}{{--f:{c}}}" for i, c in enumerate(theme["levels"]))
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="A car driving the fastest route across six months of GitHub contributions">
<style>
text{{font:11px -apple-system,"Segoe UI",Helvetica,Arial,sans-serif;fill:{theme["text"]}}}
{fills}.d{{fill:var(--f)}}
.w{{animation:w {CYCLE}s linear infinite}}
.r{{fill:none;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;animation:r {CYCLE}s ease-in-out infinite}}
.car{{offset-path:path("{line}");offset-distance:100%;animation:c {CYCLE}s ease-in-out infinite}}
@keyframes w{{0%{{fill:var(--f)}}1.5%{{fill:{theme["wave"]}}}11%,100%{{fill:var(--f)}}}}
@keyframes r{{0%,34%{{stroke-dashoffset:1;opacity:1}}80%,95%{{stroke-dashoffset:0;opacity:1}}99%{{stroke-dashoffset:0;opacity:0}}100%{{stroke-dashoffset:1;opacity:0}}}}
@keyframes c{{0%,34%{{offset-distance:0%;opacity:1}}80%,95%{{offset-distance:100%;opacity:1}}99%{{offset-distance:100%;opacity:0}}100%{{offset-distance:0%;opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.w,.r,.car{{animation:none}}}}
</style>''']

    last_label = -4
    for x, days in enumerate(weeks):
        first = next((d for d in days if d["date"].endswith("-01")), None)
        if first and x - last_label >= 3 and x < len(weeks) - 1:
            out.append(f'<text x="{LEFT + x * STEP}" y="20">{MONTHS[int(first["date"][5:7]) - 1]}</text>')
            last_label = x

    slowest = max(reached.values()) or 1
    for (x, y), lvl in level.items():
        wave = ""
        if (x, y) in reached:
            wave = f' style="animation-delay:{SEARCH * reached[x, y] / slowest:.2f}s"'
        out.append(f'<rect x="{LEFT + x * STEP}" y="{TOP + y * STEP}" width="{SIZE}" height="{SIZE}" rx="2.5" '
                   f'class="d l{lvl}{" w" if wave else ""}"{wave}/>')

    end_x, end_y = center(route[-1])
    out.append(f'<path d="{line}" pathLength="1" class="r" stroke="{theme["halo"]}" stroke-width="7"/>')
    out.append(f'<path d="{line}" pathLength="1" class="r" stroke="{theme["route"]}" stroke-width="3.5"/>')
    out.append(f'<circle cx="{end_x}" cy="{end_y}" r="8.5" fill="none" stroke="{theme["route"]}" stroke-width="2"/>')
    out.append(f'<g class="car"><rect x="-9" y="-5.5" width="18" height="11" rx="4" fill="{theme["route"]}" '
               f'stroke="{theme["halo"]}" stroke-width="1.5"/>'
               f'<rect x="1" y="-3.5" width="3.5" height="7" rx="1" fill="{theme["glass"]}"/>'
               f'<rect x="-6" y="-3" width="2" height="6" rx="1" fill="{theme["glass"]}"/></g>')
    return "\n".join(out + ["</svg>", ""])


def main():
    weeks = fetch_weeks()
    level = {(x, d["weekday"]): LEVELS.index(d["contributionLevel"])
             for x, days in enumerate(weeks) for d in days}
    cells = sorted(level)
    route, reached = dijkstra(level, cells[0], cells[-1])
    os.makedirs("dist", exist_ok=True)
    for name, theme in THEMES.items():
        with open(f"dist/route-{name}.svg", "w", encoding="utf-8") as f:
            f.write(draw(weeks, level, route, reached, theme))


if __name__ == "__main__":
    main()
