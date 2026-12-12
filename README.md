# plugin.video.cb20

A kodi plugin for streaming cams from chaturbate.com.

> **Note (December 2026): streams currently play with Kodi 22 only.** This is work in progress: we are still looking for a way to get Kodi 21 working again. Until then, please use Kodi 22.
>
> What we know so far: since December 11, 2026 the stream servers (live.mmcdn.com) answer the stream playlist request with HTTP 403 unless it comes over HTTP/2 with browser-like request headers. Requests over HTTP/1.1 or with Kodi's own user agent are refused. The add-on now hands the stream to inputstream.adaptive, which loads it through Kodi's network library over HTTP/2 with the add-on's headers. Kodi 21 does the same, but still gets 403. The difference we found is the encryption library: Kodi 21 is built with OpenSSL 1.1.1, Kodi 22 with OpenSSL 3.5. Which detail of the connection the server checks is not known yet, and an add-on cannot replace this library.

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
