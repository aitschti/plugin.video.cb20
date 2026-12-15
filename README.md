# plugin.video.cb20

> **cb20 is no longer developed. Development continues in its successor CB: <https://github.com/aitschti/plugin.video.cb>**
>
> CB has everything from cb20 v26.12.12.1, plus an optional online account (the rooms you follow on Chaturbate in Kodi, follow and unfollow them from the context menu). CB has its own addon id, so it installs next to cb20.
>
> **Moving to CB:**
>
> - Favourites: run "Backup Favourites" in cb20, then "Restore Favourites" in CB with the same backup folder. Both addons use the same backup file name, so a later backup from either addon overwrites the other one's backup in that folder.
> - Other settings start with their defaults in CB.

A kodi plugin for streaming cams from chaturbate.com. Works with Kodi 21 and newer.

> **Note (December 2026):** since December 11, 2026 the stream servers (live.mmcdn.com) answer with HTTP 403 unless the request comes over HTTP/2, with browser-like request headers and from a client that offers only modern TLS ciphers. Clients that still offer the legacy ciphers of older OpenSSL defaults, as Kodi 21's network library does, are refused even over HTTP/2. The add-on therefore hands the stream to inputstream.adaptive, which loads it through Kodi's network library over HTTP/2 with the add-on's headers and a modern cipher list (Kodi's `sslcipherlist` option). Since December 12 the servers also refuse browser user agents from clients that are no browser, so the add-on sends the user agent of Apple's media player (AppleCoreMedia) for the stream.

Tested on Android (Fire TV) and Windows, should work fine with other Linux systems. Not available in a kodi repository, so use "Install from ZIP" in kodi and point to the zip file to install (Allow install from unknown source under Settings > System > Add-ons Unknown sources).

## Features

- Listing of cams for all main categories
- Pagination for listings (set cams per page and type of listing in settings)
- Search for cam (exact name and fuzzy search)
- Favourites list (with backup/restore function. Set path in settings first!)
- Online status of favourites, checked when opening the list: live cams show their preview image, all others a status icon (offline, private, group/hidden, away) and the status in the label. Can be turned off in settings.
- Selecting a cam that is not available only shows its status, a stream that is already playing keeps running.
- When streaming a cam use info button for additional info about the room.
- Languages: English, German, Spanish, French, Italian, Portuguese (Brazil), Dutch and Polish. Follows the Kodi language by default, can be set separately in the add-on settings.

## Recommended settings

- Tested with Estuary skin only
- "Info wall" is the recommended view for listings as you get a little more details about the cam
- Sort by play counter, descending (shows and sort by viewer number)
- Check setting for thumbnails to "Delete thumbnails every time you open a list". This will send a lot more requests to the site, but you will get newest preview images. Otherwise Kodi will serve cached versions and therefore possibly outdated images, if you do not clean caches otherwise. Default off to minimize requests.
