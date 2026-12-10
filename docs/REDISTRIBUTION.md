# Redistribution review for the commercial candidate

This is the engineering review of the shipped files and upstream terms. A commercial launch remains blocked until the publisher documents the remaining license, source-delivery, and patent decisions for its distribution territories.

## Hush speech enhancement

The exact Hush v1.0.0 runtime and model are identified by the immutable blob hashes in [the build script](../standalone/build/release.py). Upstream declares Apache-2.0 for Hush and its pretrained model. The same tagged project lists ESC-50 among its noise datasets. ESC-50 describes its dataset license as CC BY-NC 3.0, with a separately identified ESC-10 exception. The public documents establish that the dataset was listed and that the model was offered under Apache-2.0. They do not document which ESC-50 recordings went into this exact checkpoint or show a separate commercial grant for restricted training material. That gap is not a determination that the dataset license applies to the weights. [Hush model and license](https://github.com/pulp-vision/Hush/tree/v1.0.0#license) · [Tagged dataset list](https://github.com/pulp-vision/Hush/blob/v1.0.0/DATASETS.md) · [ESC-50 license](https://github.com/karolpiczak/ESC-50#license)

The commercial workflow builds with `--commercial`. It omits the Hush DLL, weights, and speech-model notices, hides speech-model controls, and plays the original files even if a prior profile contains enhanced copies. Those files and preferences are kept locally. The equalizer remains available. The commercial edition also disables the community updater so a community package cannot silently add the excluded components. Approve and document a commercial update channel before offering automatic updates.

To reconsider inclusion, obtain a written response from the model publisher about the exact `advanced_dfnet16k_model_best_onnx.tar.gz` artifact (Git blob `2838b4a4ec8ed2cb7bff4cd4e89f8bff828e3db0`). Ask whether any ESC-50 material outside ESC-10 or other noncommercial material was used for that artifact, and for the evidence supporting paid redistribution of the checkpoint and Windows runtime. Keep the review with release records.

## VLC 3.0.24 modules and codecs

| Component | Evidence and disposition |
| --- | --- |
| libVLC core | VideoLAN identifies libVLC as LGPL. The candidate includes the exact release's GPL notice and verified LGPL notice. Preserve source access and assess all obligations for the binary and the shipped modules. |
| FAAD AAC wrapper | The VLC source header identifies a GPL-linked dependency. The commercial build excludes `codec/libfaad_plugin.dll`. |
| Channel mixers and Musepack demuxer | The Dolby surround, headphone mixer, mono mixer and Musepack source files have GPL headers. Their four DLLs are excluded from the commercial build. |
| FFmpeg / avcodec | `codec/libavcodec_plugin.dll` is retained. The precise linked FFmpeg configuration and its external codec libraries must be traced. Determine the license of the actual binary and obtain corresponding sources, configuration and notices. The VLC wrapper's source header alone does not establish the terms of all linked code. |
| AAC / other codec patents | Removing FAAD2 alone does not remove AAC capability because avcodec remains. Via LA describes an AAC portfolio for end-user decoders. Determine actual enabled decoders, markets and required grants. If this cannot be documented, select an approved runtime and enable only cleared formats, then retest playback. |

[VideoLAN licensing FAQ](https://docs.videolan.me/vlc-user/desktop/3.0/en/support/faq/legalconcerns.html) · [VLC 3.0.24 source archive](https://download.videolan.org/pub/videolan/vlc/3.0.24/vlc-3.0.24.tar.xz) · [FFmpeg compliance guidance](https://ffmpeg.org/legal.html) · [Via LA AAC portfolio](https://www.via-la.com/licensing-programs/aac/)

The reviewed source archive SHA-256 is `e7cab503d1d7d5849b89d2cf0e1ee60d0ef6d012407791b644b9cfc0cc225fdf`; the Windows binary archive SHA-256 is `fcf30850371ad10c9373cc4f0f4501e7dee49e3e9ae9f20c72fb2661a1ca6323`. Relevant source files are `modules/codec/faad.c`, `modules/audio_filter/channel_mixer/{dolby,headphone,mono}.c`, `modules/demux/mpc.c`, and `contrib/src/{ffmpeg,faad2,mpg123}/rules.mak`. Use the signed candidate's file inventory to record evidence for every retained DLL, its dependencies and the target territories. The omissions reduce the review surface and leave the remaining review open.
