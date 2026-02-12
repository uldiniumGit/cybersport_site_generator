import json
from config import DOMAIN


def generate_seo_meta(title: str, description: str, url: str):
    """
    Генерация SEO meta-тегов
    """

    return f"""
    <title>{title}</title>
    <meta name="description" content="{description}">
    <link rel="canonical" href="{url}">
    """


def generate_schema(matches: list, page_title: str, page_url: str):
    """
    Генерация Schema.org микроразметки
    Используем тип SportsEvent
    """

    events = []

    for match in matches:
        events.append({
            "@type": "SportsEvent",
            "name": match["teams"],
            "startDate": match["begin_at"],
            "eventStatus": match["status"],
            "location": {
                "@type": "VirtualLocation",
                "url": match["stream"] or DOMAIN
            },
            "organizer": {
                "@type": "Organization",
                "name": match["tournament"]
            }
        })

    schema = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": page_title,
        "url": page_url,
        "itemListElement": events
    }

    return f"""
    <script type="application/ld+json">
    {json.dumps(schema, ensure_ascii=False, indent=2)}
    </script>
    """
