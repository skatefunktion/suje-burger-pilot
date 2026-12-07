import argparse
import base64
import io
import json
import re
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw


HERE = Path(__file__).resolve().parent


def storyboard_rows():
    for line in (HERE / "storyboard.md").read_text(encoding="utf-8").splitlines():
        if re.match(r"\| \d{2} \|", line):
            _, span, _, _, marker, caption = (field.strip() for field in line.strip("|").split("|"))
            start, end = map(int, span.split("–"))
            yield start, end, marker, caption.replace("<br>", "\n")


def render(chrome, output):
    cmd = [
        chrome, "--headless", "--allow-file-access-from-files", "--disable-dev-shm-usage",
        "--virtual-time-budget=10000", "--dump-dom", (HERE / "preview.html").as_uri() + "?export",
    ]
    result = subprocess.run(
        cmd, capture_output=True, encoding="utf-8", errors="replace", check=True, timeout=90,
    )
    payload = re.search(r'<pre id="export" hidden="">(.*?)</pre>', result.stdout, flags=re.S)
    if not payload:
        raise RuntimeError("Chrome did not export any storyboard frames.\n" + result.stderr[-2000:])

    frames = json.loads(payload[1])
    expected = list(storyboard_rows())
    if len(frames) != len(expected) or len(expected) != 25:
        raise ValueError("The canvas and storyboard must both have 24 cuts and one coda.")
    if [start for start, *_ in expected] != [0] + [end for _, end, *_ in expected[:-1]] or expected[-1][1] != 1728:
        raise ValueError("Storyboard frames must cover 0–1727 without gaps or overlaps.")

    images = []
    for item, (start, _, marker, caption) in zip(frames, expected):
        if (item["frame"], item["marker"], item["caption"]) != (start, marker, caption):
            raise ValueError(f"Canvas frame {start} does not match the storyboard.")
        data = base64.b64decode(item["png"], validate=True)
        with Image.open(io.BytesIO(data)) as source:
            rgb = source.convert("RGB")
        if rgb.size != (1080, 1080) or len(rgb.resize((36, 36)).getcolors(1296)) < 30:
            raise ValueError(f"Canvas frame {start} has the wrong size or is blank.")
        images.append((start, data, rgb))
    if len({data for _, data, _ in images}) != len(images):
        raise ValueError("Two storyboard previews are identical.")

    output.mkdir(parents=True, exist_ok=True)
    tile, pad, footer = 270, 13, 20
    sheet = Image.new("RGB", (5 * tile + 6 * pad, 5 * (tile + footer) + 6 * pad), "#dfd3bb")
    draw = ImageDraw.Draw(sheet)
    for i, (start, data, rgb) in enumerate(images):
        (output / f"{i + 1:02d}-f{start:04d}.png").write_bytes(data)
        x = pad + i % 5 * (tile + pad)
        y = pad + i // 5 * (tile + footer + pad)
        sheet.paste(rgb.resize((tile, tile), Image.Resampling.LANCZOS), (x, y))
        draw.text((x, y + tile + 5), f"{i + 1:02d}    F{start:04d}", fill="#513b2d")
    sheet.save(output / "contact-sheet.png")
    print(f"Rendered and checked {len(images)} distinct 1080×1080 frames + contact-sheet.png in {output.resolve()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render and validate the donkatsu storyboard PNGs.")
    parser.add_argument("output", type=Path)
    parser.add_argument("--chrome", default="google-chrome", help="Chrome or Chromium executable")
    args = parser.parse_args()
    render(args.chrome, args.output)
