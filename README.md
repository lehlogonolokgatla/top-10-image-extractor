---
title: Image Color Extractor
colorFrom: blue
colorTo: pink
sdk: gradio
sdk_version: 6.7.0
app_file: app.py
pinned: false
---

# Image Color Extractor

Portfolio-ready Gradio app that extracts dominant colors from an uploaded image using K-Means clustering.

## Features

- Upload JPG/PNG and extract top dominant colors
- Palette cards with HEX, RGB, and prevalence percent
- Safer temporary file handling for concurrent requests
- Environment-driven launch config for local/dev/prod
- Basic test suite for extractor and app contract

## Project Structure

- `app.py` - Gradio interface and request handling
- `color_extractor.py` - color extraction logic
- `tests/` - pytest test suite
- `Dockerfile` - container deployment
- `DEPLOYMENT.md` - live deployment options

## Local Setup (Windows cmd)

```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements-dev.txt
```

## Run Locally

```bat
set GRADIO_SHARE=false
python app.py
```

Then open `http://127.0.0.1:7860`.

## Run Tests

```bat
pytest -q
```

## Environment Variables

Copy `.env.example` values into your host configuration:

- `GRADIO_SERVER_NAME` (default: `127.0.0.1`)
- `GRADIO_SERVER_PORT` (default: `7860`)
- `GRADIO_SHARE` (default: `false`)
- `SHOW_DEBUG_JSON` (default: `false`)

## Security Notes

- Public sharing is disabled by default (`GRADIO_SHARE=false`).
- Dependencies use patched minimum versions from recent advisories.
- Uploaded images are processed through unique temp files with guaranteed cleanup.

## Portfolio Tips

- Add screenshots/GIF in your portfolio page and link to the live demo.
- Include a short note on algorithm and tradeoffs (speed vs color count).
- Add a small "Known limitations" section to show engineering maturity.
