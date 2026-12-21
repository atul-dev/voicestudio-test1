# VoiceStudio online (free)

Run [VoiceStudio](https://github.com/debpalash/VoiceStudio) in the browser for free.

VoiceStudio has two parts:

| Part | What it is | Where it runs for free |
|------|------------|------------------------|
| Web UI | React app (just files) | **GitHub Pages** or Cloudflare Pages |
| Backend | Python + PyTorch AI models (needs several GB RAM) | **Hugging Face Spaces** (free CPU) |

GitHub Pages and Cloudflare Pages can only host files, so they **cannot run the AI models**.
On its own the web page just shows "Retry". You need the backend on Hugging Face as well.

## Step 1 – Backend on Hugging Face Spaces (free)

1. Sign up at https://huggingface.co and click **New Space**.
2. Name it (e.g. `voicestudio`), choose **Docker → Blank**, hardware **CPU basic (free)**.
3. Upload the two files from [`huggingface-space/`](huggingface-space/) (`Dockerfile` and `README.md`).
4. In the Space **Settings → Variables and secrets**, add a **secret** `OMNIVOICE_API_KEY`
   with a long random value (this is your password).
5. Wait for it to build (pulling the image takes a while). Your backend URL is
   `https://<your-hf-username>-voicestudio.hf.space`.

That URL alone already serves the full app, so you can try VoiceStudio right there.
The free CPU is slow, and the Space sleeps after ~48 h without use; files you make are lost on restart.

## Step 2 – Web UI on GitHub Pages (optional, nicer address)

1. Run the workflow once (step 3) so the `gh-pages` branch exists, then set repo **Settings → Pages → Source: Deploy from a branch → `gh-pages` / (root)**.
2. Repo **Settings → Secrets and variables → Actions → Variables**: add `BACKEND_URL`
   = your Space URL from step 1.
3. Run the **Deploy VoiceStudio web UI to GitHub Pages** workflow (Actions tab), or push to `main`.
4. Open `https://atul-dev.github.io/voicestudio-test1/` and enter your API key when asked.

You can also point the page at any backend without rebuilding:
`https://atul-dev.github.io/voicestudio-test1/?backend=https://YOUR-SPACE.hf.space`
(remembered in that browser).

The Space's `Dockerfile` already allows requests from `https://atul-dev.github.io`
(`OMNIVOICE_ALLOWED_ORIGINS`). If you use another domain (e.g. Cloudflare Pages), add it there, comma-separated.

### Cloudflare Pages instead

Same idea: the web UI is a static folder. Run the build steps from
[`.github/workflows/pages.yml`](.github/workflows/pages.yml) and upload `upstream/frontend/dist`
with `npx wrangler pages deploy upstream/frontend/dist`. Then add your `*.pages.dev` address to
`OMNIVOICE_ALLOWED_ORIGINS` in the Space.

## License

VoiceStudio is AGPL-3.0. This repo only contains deployment glue; the app is built from the upstream source.
