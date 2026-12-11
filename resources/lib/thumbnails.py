"""Delete the site's cached preview images, used by addon.py and helperscript.py"""
import os
import re
import glob
import sqlite3
import xbmcvfs

PATH_DATABASE = xbmcvfs.translatePath("special://database/")
PATH_THUMBS = xbmcvfs.translatePath("special://thumbnails/")
THUMB_URL_PATTERN = "%thumb.live.mmcdn.com%"


def get_textures_db():
    """Path of Kodi's texture database or None. The number in the file name changes
    with Kodi versions (Textures13.db in Kodi 20/21, Textures14.db in Kodi 22)."""
    dbs = glob.glob(os.path.join(PATH_DATABASE, "Textures*.db"))
    if not dbs:
        return None
    return max(dbs, key=lambda path: int(re.sub(r"\D", "", os.path.basename(path)) or 0))


def delete_thumbnails():
    """Delete cached preview images from disk and texture database, return the number of entries"""
    db = get_textures_db()
    if not db:
        return 0

    conn = sqlite3.connect(db)
    try:
        rows = conn.execute("SELECT cachedurl FROM texture WHERE url LIKE ?", (THUMB_URL_PATTERN,)).fetchall()
        for (cachedurl,) in rows:
            path = os.path.join(PATH_THUMBS, cachedurl)
            if os.path.exists(path):
                os.remove(path)
        conn.execute("DELETE FROM texture WHERE url LIKE ?", (THUMB_URL_PATTERN,))
        conn.commit()
    finally:
        conn.close()
    return len(rows)
