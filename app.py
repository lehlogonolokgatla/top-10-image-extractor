# app.py - Gradio Interface for Image Color Extractor
import os
import tempfile
from typing import Any

import gradio as gr

from color_extractor import get_top_n_colors


def _text_color_for_background(rgb: tuple[int, int, int]) -> str:
    """Choose readable foreground text color based on perceived brightness."""
    r, g, b = rgb
    return "white" if (r * 0.299 + g * 0.587 + b * 0.114) < 186 else "black"


def display_color_palette(image_input_pil: Any, num_colors: int):
    """Process uploaded image and return status, HTML palette, and raw data."""
    if image_input_pil is None:
        return "Please upload an image file.", "", []

    temp_image_path = None
    try:
        # Use a unique temp file per request to avoid collisions under concurrent usage.
        with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as temp_file:
            temp_image_path = temp_file.name
        image_input_pil.save(temp_image_path)

        top_colors_info = get_top_n_colors(temp_image_path, num_colors=num_colors)
        if not top_colors_info:
            return "No dominant colors could be extracted from this image.", "", []

        color_blocks_html = []
        for hex_code, rgb_tuple, percentage in top_colors_info:
            rgb = (int(rgb_tuple[0]), int(rgb_tuple[1]), int(rgb_tuple[2]))
            text_color = _text_color_for_background(rgb)
            color_blocks_html.append(
                f"""
                <div style="
                    display: inline-flex;
                    flex-direction: column;
                    justify-content: center;
                    align-items: center;
                    width: 110px;
                    height: 110px;
                    background-color: {hex_code};
                    border: 1px solid #ccc;
                    margin: 5px;
                    border-radius: 8px;
                    box-shadow: 2px 2px 5px rgba(0,0,0,0.2);
                    color: {text_color};
                    font-family: sans-serif;
                    font-size: 0.9em;
                    text-align: center;
                ">
                    <strong>{hex_code}</strong><br>
                    ({rgb[0]}, {rgb[1]}, {rgb[2]})<br>
                    {percentage:.2f}%
                </div>
                """
            )

        return "Top colors extracted successfully!", "".join(color_blocks_html), top_colors_info
    except Exception:
        return "An unexpected error occurred while processing the image.", "", []
    finally:
        if temp_image_path and os.path.exists(temp_image_path):
            os.remove(temp_image_path)


def build_interface() -> gr.Interface:
    """Create the Gradio interface so it can be imported by deployment platforms."""
    show_debug_json = os.getenv("SHOW_DEBUG_JSON", "false").lower() == "true"
    return gr.Interface(
        fn=display_color_palette,
        inputs=[
            gr.Image(type="pil", label="Upload Image (JPG, PNG)", interactive=True),
            gr.Slider(minimum=1, maximum=20, value=8, step=1, label="Number of Colors to Extract"),
        ],
        outputs=[
            gr.Textbox(label="Status"),
            gr.HTML(label="Top Colors Palette"),
            gr.JSON(label="Raw Color Data", visible=show_debug_json),
        ],
        title="Image Color Extractor",
        description=(
            "Upload an image to identify dominant colors. "
            "Each swatch includes HEX, RGB, and prevalence percentage."
        ),
    )


iface = build_interface()


# Launch the interface
if __name__ == "__main__":
    server_name = os.getenv("GRADIO_SERVER_NAME", "127.0.0.1")
    server_port = int(os.getenv("GRADIO_SERVER_PORT", "7860"))
    share = os.getenv("GRADIO_SHARE", "false").lower() == "true"
    iface.launch(server_name=server_name, server_port=server_port, share=share)