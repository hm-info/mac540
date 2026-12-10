"""Show a topic tree in the current language and preserve the topic on switching."""

from copy import copy

from mkdocs.structure.nav import Navigation, Section


PAIRS = (
    ("index.md", "home-en.md"),
    ("saw_notch_offset_tr.md", "saw_notch_offset_en.md"),
)


def on_page_context(context, page, config, nav, **kwargs):
    source = page.file.src_uri
    pair = next((pair for pair in PAIRS if source in pair), PAIRS[0])
    english = source == pair[1]
    language = "en" if english else "tr"
    labels = (
        ("Getting started", "Saw notch offset matrix")
        if english else
        ("Başlangıç", "Testere notch ofset matrisi")
    )
    sources = [item[1 if english else 0] for item in PAIRS]
    pages_by_source = {item.file.src_uri: item for item in nav.pages}
    pages = []
    for uri, title in zip(sources, labels):
        item = copy(pages_by_source[uri])
        item.parent = None
        item.title = title
        item.active = uri == source
        pages.append(item)

    sections = [
        Section("Saw" if english else "Testere", [pages[1]]),
    ]
    for section in sections:
        section.active = any(item.active for item in section.children)
        for item in section.children:
            item.parent = section
    localized_nav = Navigation([pages[0], *sections], pages)
    localized_nav.homepage = pages[0]

    local_config = copy(config)
    local_config["theme"] = copy(config["theme"])
    local_config["theme"]["language"] = language
    local_config["site_name"] = "MAC540 Manual"
    local_config["site_description"] = (
        "Service guides for the MAC540 machine." if english else config["site_description"]
    )
    local_config["extra"] = dict(config["extra"])
    local_config["extra"]["homepage"] = pages[0].url
    local_config["extra"]["alternate"] = [
        {"name": "Türkçe", "lang": "tr", "link": pages_by_source[pair[0]].url},
        {"name": "English", "lang": "en", "link": pages_by_source[pair[1]].url},
    ]
    current = sources.index(source) if source in sources else 0
    local_page = pages[current]
    local_page.previous_page = pages[current - 1] if current else None
    local_page.next_page = pages[current + 1] if current < len(pages) - 1 else None
    context.update(config=local_config, nav=localized_nav, page=local_page)
    return context
