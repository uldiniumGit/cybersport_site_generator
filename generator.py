import os
from pathlib import Path

from config import DOMAIN
from api.pandascore import get_matches_by_range
from services.date_service import get_day_ranges
from services.match_service import prepare_matches
from seo.schema import generate_seo_meta, generate_schema

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE_PATH = BASE_DIR / "templates" / "base.html"
OUTPUT_DIR = BASE_DIR / "output"


def load_template():
    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        return f.read()


def save_html(filename: str, content: str):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filepath = OUTPUT_DIR / filename

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def build_matches_html(matches: list):
    """
    Генерация HTML списка матчей
    """

    if not matches:
        return "<p>No matches found.</p>"

    html_blocks = []

    for match in matches:
        stream_html = (
            f'<p><a href="{match["stream"]}" target="_blank">Watch stream</a></p>'
            if match["stream"]
            else "<p>No stream available</p>"
        )

        block = f"""
        <div class="match">
            <h3>{match["tournament"]}</h3>
            <p><strong>{match["teams"]}</strong></p>
            <p>Start: {match["begin_at"]}</p>
            <p>Status: {match["status"]}</p>
            {stream_html}
        </div>
        <hr>
        """

        html_blocks.append(block)

    return "\n".join(html_blocks)


def build_page(day_key: str, start_iso: str, end_iso: str, filename: str):
    print(f"Fetching matches for {day_key}...")

    raw_matches = get_matches_by_range(start_iso, end_iso)
    prepared_matches = prepare_matches(raw_matches)

    page_titles = {
        "yesterday": "Esports Matches — Yesterday",
        "today": "Esports Matches — Today",
        "tomorrow": "Esports Matches — Tomorrow"
    }

    descriptions = {
        "yesterday": "Results of esports matches played yesterday.",
        "today": "Esports matches scheduled for today.",
        "tomorrow": "Upcoming esports matches scheduled for tomorrow."
    }

    page_title = page_titles[day_key]
    description = descriptions[day_key]
    page_url = f"{DOMAIN}/{filename}"

    seo_meta = generate_seo_meta(page_title, description, page_url)
    schema_markup = generate_schema(prepared_matches, page_title, page_url)
    matches_html = build_matches_html(prepared_matches)

    template = load_template()

    final_html = (
        template
            .replace("{{ seo_meta }}", seo_meta)
            .replace("{{ schema_markup }}", schema_markup)
            .replace("{{ page_title }}", page_title)
            .replace("{{ content }}", matches_html)
    )

    save_html(filename, final_html)

    print(f"{filename} generated.")


if __name__ == "__main__":

    day_ranges = get_day_ranges()

    pages = {
        "yesterday": "yesterday.html",
        "today": "today.html",
        "tomorrow": "tomorrow.html"
    }

    for key, filename in pages.items():
        start_iso, end_iso = day_ranges[key]
        build_page(key, start_iso, end_iso, filename)

    print("All pages generated successfully.")
