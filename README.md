# Shiur Player

A standalone Windows desktop app for listening to shiurim. Play local audio, save your place in each recording, organize collections, and use offline speech enhancement.

**[Download the Windows installer](https://github.com/dakulefsky/ShiurListener/releases/download/standalone-v0.9.29/shiur-player-setup-0.9.29.exe)** · [Release notes and portable ZIP](https://github.com/dakulefsky/ShiurListener/releases/tag/standalone-v0.9.29)

New profiles open in Hebrew. To use English, open **הגדרות וגיבוי → שפה → English**, then reopen the app.

## Project

| Folder | Contents |
| --- | --- |
| [standalone/app](standalone/app/) | Desktop interface, playback engine, library, and offline speech enhancement |
| [standalone/build](standalone/build/) | Windows installer and packaging |
| [standalone/tests](standalone/tests/) | Library, playback, interface, and installer tests |

[Build and support guide](standalone/README.md) · [Keyboard shortcuts](standalone/READ%20ME%20FIRST.txt)

Development lives here. The existing installer and in-app update feed continue to use [ShiurListener](https://github.com/dakulefsky/ShiurListener), where the Otzaria plugin and Sidekick companion are documented.

To publish a new version, update `standalone/app/version.py` and `standalone/RELEASE-NOTES.md`, then run the [ShiurListener release workflow](https://github.com/dakulefsky/ShiurListener/actions/workflows/release-standalone.yml) with the verified ShiurPlayer main commit SHA. The workflow stages and tests the installer before updating the public feed.

[Commercial release checklist](docs/COMMERCIAL-RELEASE.md) · [Local data and network behavior](docs/LOCAL-DATA.md) · [Security reporting](SECURITY.md)
