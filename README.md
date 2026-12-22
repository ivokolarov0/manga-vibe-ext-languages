# Languages for MangaVibe

A [MangaVibe](https://github.com/ivokolarov0/manga-vibe) plugin that shows the app in **Bulgarian**,
**German** or **Japanese**. MangaVibe itself is in English.

Once it's installed, everyone sees MangaVibe in their browser's language, or in the one they pick in
**Settings → Display → Language**. A text that isn't translated yet is shown in English.

## Install

In MangaVibe: **Settings → Plugins → Get more → Languages → Install**. Or by hand: copy the `languages/`
folder from the newest release's source zip into the `plugins` folder of your data folder, then **Settings →
Plugins → Reload plugins**.

Needs MangaVibe with **Plugin API 94** or newer.

**Updating:** MangaVibe offers a new version in **Settings → Plugins** when one is released.

## Translating

Each language is one gettext file, `languages/i18n/<lang>.po`. Fill in its `msgstr` lines with
[Poedit](https://poedit.net/) or any text editor, and keep the words in curly brackets (`{n}`) as they are.

MangaVibe's texts change with its versions. To bring the files up to date, with a MangaVibe checkout next to
this repo (`../manga-vibe`), run in that checkout:

    .venv/Scripts/python -m app.i18n ../manga-vibe-ext-languages/languages/i18n

It adds the new texts, empty, and takes out the ones MangaVibe no longer has. The translations are kept.
There's no need to do it for every change in MangaVibe: now and then, before a release of this plugin, is
enough.

**A new language:** `python -m app.i18n new fr ../manga-vibe-ext-languages/languages/i18n`, set its
`Plural-Forms` header, translate, and add its code to `languages` in `languages/__init__.py`.

**To publish a version:** raise `version` in `languages/__init__.py`, push it, then create a release tagged
`v<version>` (e.g. `gh release create v1.1.0 --generate-notes`).

## Tests

With a MangaVibe checkout next to this repo (`../manga-vibe`, or set `MANGAVIBE_DIR`):

    ..\manga-vibe\.venv\Scripts\python -m pytest        (Windows)
    ../manga-vibe/.venv/bin/python -m pytest              (Linux/macOS)

## Licence

MIT.
