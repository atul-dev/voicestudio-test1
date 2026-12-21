# VoiceStudio online (free)

Run [VoiceStudio](https://github.com/debpalash/VoiceStudio) in the browser for free.

VoiceStudio has two parts:

| Part | What it is | Where it runs for free |
|------|------------|------------------------|
| Web UI | React app (just files) | **GitHub Pages** or Cloudflare Pages |
| Voice models | Python + PyTorch (needs several GB RAM) | **Hugging Face Spaces**, free Gradio Space |

GitHub Pages and Cloudflare Pages can only host files, so they **cannot run the AI models**.
On its own the web page just shows "Retry".

## Step 1 – Try it free on Hugging Face Spaces (Gradio)

The free Hugging Face plan only offers **Gradio** and **Static** Spaces, so this runs
VoiceStudio's default voice engine, **OmniVoice**, with the Gradio app that ships in the
VoiceStudio repo. You get voice cloning (upload a short clip), voice design (describe a
voice), and 600+ languages, but not the full VoiceStudio desktop interface.

1. Sign up at https://huggingface.co and click **New Space**.
2. Pick **Gradio** as the SDK (any template, **Blank** is fine). Hardware: **ZeroGPU** if it is
   offered (much faster), otherwise **CPU basic · Free**. The same files work on both.
3. Upload everything in [`huggingface-space/`](huggingface-space/), keeping the folders:
   `app.py`, `requirements.txt`, `README.md`, `LICENSE` and the whole `omnivoice/` folder.
   (Easiest: **Files → Add file → Upload files**, then drag the files and the folder in.)
4. Wait for **Running**. The first start installs packages and downloads about 4 GB of
   models, so it takes several minutes.

Tested on CPU: a sentence takes about 15–30 s to generate, and cloning with automatic
transcription about 45–60 s, using about 7 GB of memory. On ZeroGPU each request borrows a
GPU for a few seconds (the OmniVoice authors run their own Space this way); ZeroGPU gives
each visitor a daily GPU-time quota.

**No storage bucket or persistent storage is needed.** The models download to the Space's
built-in disk when it starts. They are downloaded again after a restart, which only costs a
few minutes of start-up time.
The Space sleeps after ~48 h without visits and wakes up when someone opens it.
Optional: add the Space variable `NO_ASR=1` to skip the Whisper transcriber (it starts
faster, but you type the reference clip's words yourself).

## Step 2 – Full VoiceStudio web UI on GitHub Pages (needs the full backend)

The GitHub Pages site is the complete VoiceStudio interface, but it needs the **full
VoiceStudio backend**, which only runs as a Docker container. The free Gradio Space above
is **not** that backend. Run it on your own computer
(`docker run ... ghcr.io/debpalash/voicestudio:stable`, see the VoiceStudio README) or on a
host that supports Docker, and set `OMNIVOICE_ALLOWED_ORIGINS=https://atul-dev.github.io` on it.

1. Run the workflow once (step 3) so the `gh-pages` branch exists, then set repo **Settings → Pages → Source: Deploy from a branch → `gh-pages` / (root)**.
2. Repo **Settings → Secrets and variables → Actions → Variables**: add `BACKEND_URL`
   = the address of your full backend.
3. Run the **Deploy VoiceStudio web UI to GitHub Pages** workflow (Actions tab), or push to `main`.
4. Open `https://atul-dev.github.io/voicestudio-test1/studio/` and enter your API key when asked.

The site's home page, `https://atul-dev.github.io/voicestudio-test1/`, embeds the free
Hugging Face Space from Step 1 ([`web/index.html`](web/index.html)), so it works without the full backend.

You can also point the page at any backend without rebuilding:
`https://atul-dev.github.io/voicestudio-test1/studio/?backend=https://YOUR-BACKEND`
(remembered in that browser).

### Cloudflare Pages instead

Same idea: the web UI is a static folder. Run the build steps from
[`.github/workflows/pages.yml`](.github/workflows/pages.yml) and upload `upstream/frontend/dist`
with `npx wrangler pages deploy upstream/frontend/dist`. Then add your `*.pages.dev` address to
`OMNIVOICE_ALLOWED_ORIGINS` on the backend.

## License

VoiceStudio is AGPL-3.0. This repo only contains deployment glue; the app is built from the upstream source.
