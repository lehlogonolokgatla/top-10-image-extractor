from pathlib import Path

import numpy as np
from PIL import Image

from color_extractor import get_top_n_colors, rgb_to_hex


def test_rgb_to_hex_formats_lowercase() -> None:
    assert rgb_to_hex((255, 0, 16)) == "#ff0010"


def test_get_top_n_colors_returns_expected_shape() -> None:
    results = get_top_n_colors("test_image.png", num_colors=4)

    assert isinstance(results, list)
    assert len(results) > 0

    hex_code, rgb, pct = results[0]
    assert hex_code.startswith("#") and len(hex_code) == 7
    assert len(rgb) == 3
    assert all(0 <= channel <= 255 for channel in rgb)
    assert 0.0 <= pct <= 100.0


def test_get_top_n_colors_invalid_path_returns_empty_list() -> None:
    assert get_top_n_colors("does-not-exist.png", num_colors=4) == []


def test_get_top_n_colors_caps_cluster_count_for_single_color_image(tmp_path: Path) -> None:
    image_path = tmp_path / "single_color.png"
    data = np.zeros((40, 40, 3), dtype=np.uint8)
    data[:, :] = [20, 30, 40]
    Image.fromarray(data).save(image_path)

    results = get_top_n_colors(str(image_path), num_colors=20)
    assert len(results) == 1
    assert results[0][1] == (20, 30, 40)
