import sys
import os
import sqlite3
import xbmc
import xbmcvfs

ADDON_NAME = "plugin.video.cb20"
DB_FAVOURITES_FILE = "favourites-cb.db"
DB_FAVOURITES = xbmcvfs.translatePath("special://profile/addon_data/%s/%s" % (ADDON_NAME, DB_FAVOURITES_FILE))

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from thumbnails import delete_thumbnails

# xbmc.log(ADDON_NAME + ": " + str(sys.argv), 1)

def connect_favourites_db():
    "Connect to favourites database and create one, if it does not exist." 
    
    # The add-on data folder does not exist yet on a fresh install
    xbmcvfs.mkdirs(os.path.dirname(DB_FAVOURITES))
    db_con = sqlite3.connect(DB_FAVOURITES)
    c = db_con.cursor()
    try:
        c.execute("SELECT * FROM favourites;")
    except sqlite3.OperationalError:
        c.executescript("CREATE TABLE favourites (user primary key);")
    return db_con


def add_favourite(user):
    "Adds username to database. Remove first if already exists."

    db_con = connect_favourites_db()
    c = db_con.cursor()
    c.execute("DELETE FROM favourites WHERE user = ?", (user,))
    db_con.commit()
    try:
        c.execute("INSERT INTO favourites VALUES(?)", (user,))
        db_con.commit()
    except sqlite3.IntegrityError:
        pass


def remove_favourite(user):
    "Removes username from database."

    db_con = connect_favourites_db()
    c = db_con.cursor()
    try:
        c.execute("DELETE FROM favourites WHERE user = ?", (user,))
        db_con.commit()
    except sqlite3.IntegrityError:
        pass

if sys.argv[2]:
    cmd = sys.argv[2]
    if cmd == "add_favourite":
        add_favourite(sys.argv[3])
    if cmd == "remove_favourite":
        remove_favourite(sys.argv[3])
        xbmc.executebuiltin("Container.Refresh")
    if cmd == "ctx_thumbnails_delete":
        delete_thumbnails()
        xbmc.executebuiltin("Container.Refresh")
