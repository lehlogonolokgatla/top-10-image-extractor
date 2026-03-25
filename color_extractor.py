# color_extractor.py - Core logic for color extraction
import os
from typing import Any

import numpy as np
from PIL import Image
from scipy.cluster.vq import kmeans, vq


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    """Convert an RGB tuple to a HEX string."""
    r, g, b = rgb
    return f"#{r:02x}{g:02x}{b:02x}"


def _sanitize_num_colors(num_colors: Any) -> int:
    """Normalize requested cluster count to a safe integer range."""
    try:
        value = int(num_colors)
    except (TypeError, ValueError):
        value = 8
    return max(1, min(value, 20))


def get_top_n_colors(image_path: str, num_colors: int = 10) -> list[tuple[str, tuple[int, int, int], float]]:
    """
    Extract top N dominant colors using K-Means clustering.

    Returns an empty list for invalid inputs or extraction failures.
    """
    if not image_path or not os.path.exists(image_path):
        return []

    safe_num_colors = _sanitize_num_colors(num_colors)

    try:
        with Image.open(image_path) as img:
            img_rgb = img.convert("RGB")
            # Downscale very large images to keep runtime stable for web requests.
            img_rgb.thumbnail((800, 800))
            pixels = np.array(img_rgb).reshape(-1, 3)

        if pixels.size == 0:
            return []

        unique_pixels_count = len(np.unique(pixels, axis=0))
        actual_num_clusters = min(safe_num_colors, unique_pixels_count)
        if actual_num_clusters <= 0:
            return []

        codebook, _ = kmeans(pixels.astype(float), actual_num_clusters, iter=20)
        cluster_indices, _ = vq(pixels, codebook)

        color_counts = np.bincount(cluster_indices, minlength=actual_num_clusters)
        total_pixels = len(pixels)
        color_percentages = (color_counts / total_pixels) * 100

        dominant_colors_info: list[tuple[str, tuple[int, int, int], float]] = []
        for i in range(len(codebook)):
            rgb_int = tuple(np.clip(np.round(codebook[i]), 0, 255).astype(int))
            hex_code = rgb_to_hex(rgb_int)
            percentage = float(color_percentages[i])
            dominant_colors_info.append((hex_code, rgb_int, percentage))

        dominant_colors_info.sort(key=lambda item: item[2], reverse=True)
        return dominant_colors_info
    except Exception:
        return []


if __name__ == "__main__":
    dummy_image_path = "test_image.png"
    if not os.path.exists(dummy_image_path):
        img_array = np.zeros((100, 100, 3), dtype=np.uint8)
        img_array[:50, :50] = [255, 0, 0]
        img_array[:50, 50:] = [0, 255, 0]
        img_array[50:, :50] = [0, 0, 255]
        img_array[50:, 50:] = [255, 255, 0]
        Image.fromarray(img_array).save(dummy_image_path)

    top_colors = get_top_n_colors(dummy_image_path, num_colors=10)
    if top_colors:
        for hex_code, rgb_tuple, percentage in top_colors:
            print(f"HEX: {hex_code}, RGB: {rgb_tuple}, Percentage: {percentage:.2f}%")
    else:
        print("Failed to extract colors or no colors found.")