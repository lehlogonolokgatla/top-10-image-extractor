# Deployment Guide

This project is ready to deploy as a public portfolio demo.

## Option 1: Hugging Face Spaces (Recommended for Gradio)

1. Create a new Space and choose **Gradio** SDK.
2. Push this repository to the Space.
3. Ensure `requirements.txt` is present in the repo root.
4. `runtime.txt` pins Python for consistent builds.
5. Set optional Space variables:
   - `SHOW_DEBUG_JSON=false`
6. Launch and test with multiple image types.

Notes:
- You do not need `share=True` on Spaces.
- Keep the app entrypoint as `app.py`.

## Option 2: Docker Host (Render/Railway/Fly.io/VM)

### Build

```bat
docker build -t image-color-extractor:latest .
```

### Run

```bat
docker run --rm -p 7860:7860 -e GRADIO_SERVER_NAME=0.0.0.0 -e GRADIO_SERVER_PORT=7860 -e GRADIO_SHARE=false image-color-extractor:latest
```

Open `http://127.0.0.1:7860`.

## Pre-Launch Checklist

- [ ] Run `pytest -q`
- [ ] Validate large-image behavior (speed + memory)
- [ ] Confirm no sensitive env vars are committed
- [ ] Verify README links and portfolio copy
- [ ] Add uptime monitor if hosting publicly
- [ ] Configure custom domain and HTTPS on host (if available)

## Suggested Portfolio Copy

"Built a production-ready Python + Gradio app that extracts dominant colors from uploaded images using K-Means clustering. Hardened file handling, added tests, and containerized deployment for a live public demo."