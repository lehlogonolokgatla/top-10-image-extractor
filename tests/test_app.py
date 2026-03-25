from pathlib import Path

from PIL import Image

from app import display_color_palette


def test_display_color_palette_handles_missing_image() -> None:
    status, html, payload = display_color_palette(None, 5)

    assert "upload" in status.lower()
    assert html == ""
    assert payload == []


def test_display_color_palette_returns_palette_for_valid_image() -> None:
    with Image.open("test_image.png") as img:
        status, html, payload = display_color_palette(img, 4)

    assert "success" in status.lower() or "top colors" in status.lower()
    assert "<div" in html
    assert isinstance(payload, list)
    assert len(payload) > 0


def test_display_color_palette_does_not_create_legacy_fixed_temp_file() -> None:
    legacy_temp = Path("temp_uploaded_image.png")
    if legacy_temp.exists():
        legacy_temp.unlink()

    with Image.open("test_image.png") as img:
        display_color_palette(img, 3)

    assert not legacy_temp.exists()