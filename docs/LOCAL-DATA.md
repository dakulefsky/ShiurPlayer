# Local data and network behavior

Shiur Player plays recordings from folders selected by the user. Playback and optional speech enhancement run on the computer.

| Data | Where it goes |
| --- | --- |
| Recording audio | Stays in the selected folder. Rename and collection organization can change where a file is stored. |
| Library path, listening positions, collections, bookmarks, and preferences | Stored in the local ShiurPlayerStandalone profile under `%LOCALAPPDATA%`. Exporting a backup writes these details to the file the user selects. |
| Enhanced audio | Written to a separate local cache. Settings shows its size and can clear copies other than those belonging to the active recording. |
| Application update | Choosing Check for updates requests version metadata from GitHub. If the user accepts an available update, the installer is downloaded from GitHub. The app sends its version in the update request's User-Agent and verifies the downloaded size and SHA-256. |

Avoid posting recordings, backup files, or personal paths in public issue reports. This document describes desktop behavior and is separate from the commercial publisher's privacy notice for any storefront, payments or support service.
