---
title: VoiceStudio
emoji: 🎙️
colorFrom: pink
colorTo: gray
sdk: gradio
python_version: "3.12"
app_file: app.py
pinned: false
license: agpl-3.0
---

Voice cloning and voice design with OmniVoice, the default engine of
[VoiceStudio](https://github.com/debpalash/VoiceStudio), on the free CPU tier.
The `omnivoice/` folder is copied from VoiceStudio (version 0.6.2-beta.1) (AGPL-3.0).

Runs on ZeroGPU (fast) or CPU basic (roughly 15–60 s per sentence). The first start downloads the models (a few minutes); no storage bucket is needed.
