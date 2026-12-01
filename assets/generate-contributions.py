#!/usr/bin/env python3
"""Render the public GitHub contribution calendar as a 3D chart and animated snake."""

from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import quote
from urllib.request import Request, urlopen

from generate_3d_assets import box, card, defs_common, label, svg_open

OUT = Path(__file__).resolve().parent
COLORS = ("#25304a", "#6650b1", "#8b5cf6", "#0ea5e9", "#22d3ee")
SNAKE_SECONDS = 22


class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "data-date" in attrs and "data-level" in attrs:
            self.days[date.fromisoformat(attrs["data-date"])] = int(attrs["data-level"])


def fetch_calendar(username):
    url = f"https://github.com/users/{quote(username, safe='')}/contributions"
    request = Request(url, headers={"User-Agent": "GitHub-profile-visuals"})
    with urlopen(request, timeout=30) as response:
        parser = CalendarParser()
        parser.feed(response.read().decode())
    if len(parser.days) < 350 or not all(0 <= level < len(COLORS) for level in parser.days.values()):
        raise ValueError("GitHub did not return a complete public contribution calendar")
    return parser.days


def calendar_grid(days):
    start = min(days)
    sunday = start - timedelta(days=(start.weekday() + 1) % 7)
    for day, level in sorted(days.items()):
        week, weekday = divmod((day - sunday).days, 7)
        yield week, weekday, day, level


def draw_graph(grid):
    width, height = 1200, 540
    svg = [svg_open(width, height), defs_common(), card(width, height)]
    svg.append(label(600, 53, "3D CONTRIBUTION GRAPH", 17, "#e9d5ff", ls="4"))
    svg.append(label(600, 78, "PUBLIC GITHUB ACTIVITY OVER THE PAST YEAR", 11, "#aab8d5", ls="2"))
    for week, weekday, day, level in sorted(grid, key=lambda cell: sum(cell[:2])):
        column = box(week, weekday, .87, .87, .12 + level * 2.8, COLORS[level], 19, 155, 135)
        svg.append(f'<g><title>{day.isoformat()} · Activity level {level}</title>{column}</g>')
        if day.day == 1 and week > 0:
            month = day.strftime("%b")
            svg.append(label(155 + (week - 7) * 16.45, 166 + (week + 7) * 5.7, month,
                             13, "#aab8d5"))
    for level, color in enumerate(COLORS):
        x = 565 + level * 15
        svg.append(f'<rect x="{x}" y="497" width="11" height="11" rx="2" fill="{color}"/>')
    svg.extend([
        label(552, 507, "Less", 12, "#aab8d5", anchor="end"),
        label(640, 507, "More", 12, "#aab8d5", anchor="start"),
        "</svg>",
    ])
    return "".join(svg)


def draw_snake(grid):
    width, height = 1200, 250
    svg = [svg_open(width, height), defs_common(), card(width, height)]
    svg.append(label(600, 45, "CONTRIBUTION SNAKE", 16, "#e9d5ff", ls="4"))
    last_week = max(week for week, *_ in grid)
    columns = last_week + 1
    path = [(week, row) for row in range(7)
            for week in (range(columns) if row % 2 == 0 else range(last_week, -1, -1))]
    visits = {position: index for index, position in enumerate(path)}
    left, top, step = (width - last_week * 20) / 2, 77, 20
    total = len(path) + 10
    for week, weekday, day, level in grid:
        x, y = left + week * step - 7, top + weekday * step - 7
        animation = ""
        if level:
            eaten_at = visits[week, weekday] / total
            animation = (
                f'<animate attributeName="fill" values="{COLORS[level]};{COLORS[0]};{COLORS[level]}" '
                f'calcMode="discrete" keyTimes="0;{max(.0001, eaten_at):.5f};.985" '
                f'dur="{SNAKE_SECONDS}s" repeatCount="indefinite"/>'
            )
        svg.append(f'<rect x="{x:.1f}" y="{y}" width="14" height="14" rx="3" fill="{COLORS[level]}">'
                   f'<title>{day.isoformat()}</title>{animation}</rect>')
    for index in reversed(range(8)):
        delayed_path = [path[0]] * index + path + [path[-1]] * (10 - index)
        offsets = ";".join(f"{left + col * step:.1f} {top + row * step}" for col, row in delayed_path)
        color = "#f9a8d4" if index == 0 else "#a78bfa"
        opacity = 1 - index * .08
        svg.append(f'<g transform="translate({left:.1f} {top})">'
                   f'<animateTransform attributeName="transform" type="translate" values="{offsets}" '
                   f'calcMode="discrete" dur="{SNAKE_SECONDS}s" repeatCount="indefinite"/>'
                   f'<rect x="-7" y="-7" width="14" height="14" rx="4" fill="{color}" opacity="{opacity:.2f}"/>')
        if index == 0:
            svg.append('<circle cx="-2.5" cy="-2" r="1.35" fill="#1e1438"/>'
                       '<circle cx="2.5" cy="-2" r="1.35" fill="#1e1438"/>')
        svg.append("</g>")
    svg.append("</svg>")
    return "".join(svg)



def draw_activity(grid):
    """Show how many days had public activity in each of the last 26 weeks."""
    width, height = 1200, 315
    svg = [svg_open(width, height), defs_common(), card(width, height)]
    svg.append(label(600, 43, "CONTRIBUTION ACTIVITY", 17, "#e9d5ff", ls="4"))
    svg.append(label(600, 67, "ACTIVE DAYS PER WEEK · LAST 26 WEEKS", 11, "#aab8d5", ls="2"))
    first_week = max(week for week, *_ in grid) - 25
    counts = [0] * 26
    month_labels = {}
    for week, _, day, level in grid:
        index = week - first_week
        if index >= 0:
            counts[index] += int(level > 0)
            if day.day == 1:
                month_labels[index] = day.strftime("%b")
    x0, y0, dx, dy = 87, 247, 41, 21
    for count in (0, 2, 4, 6):
        y = y0 - count * dy
        svg.append(f'<path d="M {x0} {y} H {x0 + 25 * dx}" stroke="#38496c" stroke-dasharray="4 5"/>')
        svg.append(label(x0 - 13, y + 4, str(count), 12, "#aab8d5", anchor="end"))
    points = [(x0 + index * dx, y0 - count * dy) for index, count in enumerate(counts)]
    line = " ".join(f"{x},{y}" for x, y in points)
    svg.append(f'<polygon points="{x0},{y0} {line} {points[-1][0]},{y0}" fill="#22d3ee" opacity=".12"/>')
    svg.append(f'<polyline points="{line}" fill="none" stroke="#22d3ee" stroke-width="2.5"/>')
    for (x, y), count in zip(points, counts):
        svg.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#f472b6"><title>{count} active days</title></circle>')
    for index, month in month_labels.items():
        svg.append(label(x0 + index * dx, y0 + 27, month, 12, "#aab8d5"))
    svg.append("</svg>")
    return "".join(svg)


if __name__ == "__main__":
    calendar = list(calendar_grid(fetch_calendar(sys.argv[1])))
    for filename, artwork in (
        ("contributions-3d.svg", draw_graph(calendar)),
        ("contribution-activity.svg", draw_activity(calendar)),
        ("contribution-snake.svg", draw_snake(calendar)),
    ):
        (OUT / filename).write_text(artwork + "\n", encoding="utf-8")
