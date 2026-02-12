from flask import Flask, render_template, render_template_string
from pathlib import Path


from config import DOMAIN
from api.pandascore import get_matches_by_range
from services.date_service import get_day_ranges
from services.match_service import prepare_matches
from seo.schema import generate_seo_meta, generate_schema

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_PATH = BASE_DIR / "templates" / "base.html"


def load_template():
    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        return f.read()


def build_matches_html(matches: list):
    if not matches:
        return "<p>No matches found.</p>"

    html_blocks = []

    for match in matches:
        block = f"""
        <div class="match-card">
            <div class="tournament">{match["tournament"]}</div>
            <div class="teams">{match["teams"]}</div>
            <div class="meta">Start: {match["begin_at"]}</div>
            <div class="meta">Status: {match["status"]}</div>
        </div>
        """
        html_blocks.append(block)

    return "\n".join(html_blocks)


def build_page(day_key: str):
    day_ranges = get_day_ranges()
    start_iso, end_iso = day_ranges[day_key]

    raw_matches = get_matches_by_range(start_iso, end_iso)
    prepared_matches = prepare_matches(raw_matches)

    page_title = f"Esports Matches — {day_key.capitalize()}"
    page_url = f"{DOMAIN}/generate/{day_key}"

    seo_meta = generate_seo_meta(page_title, page_title, page_url)
    schema_markup = generate_schema(prepared_matches, page_title, page_url)
    matches_html = build_matches_html(prepared_matches)

    template = load_template()

    return (
        template
            .replace("{{ seo_meta }}", seo_meta)
            .replace("{{ schema_markup }}", schema_markup)
            .replace("{{ page_title }}", page_title)
            .replace("{{ content }}", matches_html)
    )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate/<day>")
def generate(day):
    if day not in ["yesterday", "today", "tomorrow"]:
        return "Invalid day", 404

    return render_template_string(build_page(day))


if __name__ == "__main__":
    app.run(debug=True)
