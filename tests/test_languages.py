"""The languages plugin: its .po files can be read and used, and MangaVibe shows them. A text that isn't
translated yet is fine (it's shown in English), so new texts in MangaVibe never fail these."""

from pathlib import Path

import pytest

from app import i18n

FOLDER = Path(__file__).resolve().parent.parent / "languages" / "i18n"
PO_FILES = sorted(FOLDER.glob("*.po"))


@pytest.mark.parametrize("po", PO_FILES, ids=lambda p: p.name)
def test_file_is_readable(po):
    text = po.read_text(encoding="utf-8")
    assert i18n.header_fields(i18n.parse_po(text)).get("Language") == po.stem
    cat = i18n.Catalog.from_po(po.stem, text)
    assert cat.nplurals >= 1 and cat.messages


@pytest.mark.parametrize("po", PO_FILES, ids=lambda p: p.name)
def test_translations_keep_the_placeholders(po):
    """A translation that drops or misspells a {name} would show the wrong thing (or a raw {name})."""
    cat = i18n.Catalog.from_po(po.stem, po.read_text(encoding="utf-8"))
    for msgid, value in cat.messages.items():
        if isinstance(value, list):
            assert len(value) == cat.nplurals, f"{msgid!r} needs {cat.nplurals} forms"
            for form in value:
                extra = i18n.placeholders(form) - i18n.placeholders(msgid) - {"n"}
                assert not extra, f"{msgid!r} -> {form!r} has {extra}"
        else:
            assert i18n.placeholders(value) == i18n.placeholders(msgid), f"{msgid!r} -> {value!r}"


def test_mangavibe_has_the_languages(client):
    assert i18n.languages() == ["en", *(p.stem for p in PO_FILES)]
    for lang, search in [("bg", "Търсене в библиотеката"), ("de", "Bibliothek durchsuchen")]:
        r = client.get("/", headers={"Accept-Language": lang})
        assert r.headers["content-language"] == lang and search in r.text
    with i18n.using("ja"):
        assert i18n.t("Settings") == "設定"


def test_picked_in_settings(client):
    try:
        assert client.put("/api/settings", json={"language": "de"}).status_code == 200
        assert '<html lang="de"' in client.get("/", headers={"Accept-Language": "bg"}).text
    finally:
        client.put("/api/settings", json={"language": "auto"})


def test_switched_off_mangavibe_is_english_again(client):
    try:
        client.put("/api/plugins/languages", json={"enabled": False})
        assert i18n.languages() == ["en"]
        assert client.get("/", headers={"Accept-Language": "de"}).headers["content-language"] == "en"
    finally:
        client.put("/api/plugins/languages", json={"enabled": True})
