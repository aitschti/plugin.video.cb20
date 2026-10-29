"""Localized strings with an add-on specific language override.

L(id, text) returns the translation for string id. The language comes from the
add-on setting "ui_language": 0 = Kodi default (getLocalizedString), otherwise
the strings.po of the chosen language is parsed directly. text is the en_gb
msgid and is returned if the id is missing or empty.
"""
import os
import re
import xbmcaddon

ADDON_NAME = "plugin.video.cb20"
LANG_SETTING = "ui_language"
# Index = value of setting ui_language (0 = Kodi default)
LANG_FOLDERS = (None, "resource.language.en_gb", "resource.language.de_de", "resource.language.es_es",
                "resource.language.fr_fr", "resource.language.it_it", "resource.language.pt_br",
                "resource.language.nl_nl", "resource.language.pl_pl")

_ADDON = xbmcaddon.Addon(id=ADDON_NAME)
_LANG_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "language")
_PO_ENTRY = re.compile(r'msgctxt\s+"#(\d+)"\s+msgid\s+"((?:[^"\\]|\\.)*)"\s+msgstr\s+"((?:[^"\\]|\\.)*)"')
_PO_ESCAPES = {'n': '\n', 't': '\t', '"': '"', '\\': '\\'}

_folder = False  # not read yet
_strings = None


def _unescape(s):
    return re.sub(r'\\(.)', lambda m: _PO_ESCAPES.get(m.group(1), m.group(1)), s)


def _load_po(folder):
    """Parse strings.po into {id: text}; empty msgstr falls back to msgid"""
    result = {}
    try:
        with open(os.path.join(_LANG_DIR, folder, "strings.po"), encoding="utf-8") as f:
            content = f.read()
    except OSError:
        return result
    for sid, msgid, msgstr in _PO_ENTRY.findall(content):
        result[int(sid)] = _unescape(msgstr or msgid)
    return result


def _language_folder():
    global _folder
    if _folder is False:
        try:
            index = _ADDON.getSettingInt(LANG_SETTING)
        except Exception:
            index = 0
        _folder = LANG_FOLDERS[index] if 0 <= index < len(LANG_FOLDERS) else None
    return _folder


def L(string_id, text=""):
    """Localized string for string_id, text (en_gb msgid) as fallback"""
    global _strings
    folder = _language_folder()
    if folder is None:
        result = _ADDON.getLocalizedString(string_id)
    else:
        if _strings is None:
            _strings = _load_po(folder)
        result = _strings.get(string_id, "")
    return result or text
