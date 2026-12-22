"""Languages for MangaVibe: Bulgarian, German and Japanese. A folder plugin: this folder goes into MangaVibe's
data folder as plugins/languages/ (see the README). Needs Plugin API 94 (MangaVibe with Plugin.languages).

Each language is one gettext file, i18n/<lang>.po: MangaVibe's English texts and their translations. A text
without one is shown in English.
"""

from app.plugins import API_VERSION, Plugin

if API_VERSION < 94:
    raise RuntimeError("Languages needs a newer MangaVibe (Plugin API 94): update MangaVibe first.")


class Languages(Plugin):
    id = "languages"
    name = "Languages"
    version = "1.0.0"  # a release tagged v<version> is offered as an update (see README)
    repo = "ivokolarov0/manga-vibe-ext-languages"
    category = "appearance"
    description = "MangaVibe in Bulgarian, German and Japanese. Pick one in Settings → Display → Language."
    permissions = ["Translates the app's texts; connects to nothing"]
    languages = ["bg", "de", "ja"]
