from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SCREENSHOTS = ROOT / "screenshots"
PROJECT_DOCS = ROOT / "projects" / "reliable-customer-data-sync" / "docs"


def font(size: int, bold: bool = False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def fit_image(path: Path, width: int, height: int):
    image = Image.open(path).convert("RGB")
    image.thumbnail((width, height), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (width, height), "#f4f6f8")
    x = (width - image.width) // 2
    y = (height - image.height) // 2
    canvas.paste(image, (x, y))
    return canvas


def main():
    old = fit_image(SCREENSHOTS / "community-operations-n8n-canvas.png", 720, 532)
    final = fit_image(SCREENSHOTS / "community-operations-n8n-final.png", 720, 532)
    header_h = 96
    gap = 24
    output = Image.new("RGB", (old.width * 2 + gap, header_h + old.height), "#111827")
    draw = ImageDraw.Draw(output)
    title_font = font(30, True)
    label_font = font(22, True)
    subtitle_font = font(15)
    draw.text((28, 16), "n8n workflow debugging progression", fill="#ffffff", font=title_font)
    draw.text((28, 57), "Sanitized portfolio reconstruction — visual cleanup after field-mapping fix", fill="#cbd5e1", font=subtitle_font)
    output.paste(old, (0, header_h))
    output.paste(final, (old.width + gap, header_h))
    draw.rectangle((0, header_h, old.width, header_h + 44), fill="#b45309")
    draw.rectangle((old.width + gap, header_h, output.width, header_h + 44), fill="#047857")
    draw.text((24, header_h + 8), "BEFORE — initial/debug canvas", fill="#ffffff", font=label_font)
    draw.text((old.width + gap + 24, header_h + 8), "AFTER — clean final canvas", fill="#ffffff", font=label_font)
    output.save(SCREENSHOTS / "community-operations-before-after.png", optimize=True)

    # Keep the existing PNG path while reducing the oversized synthetic summary asset.
    summary = Image.open(PROJECT_DOCS / "sync-run-summary.png").convert("RGB")
    summary.thumbnail((1800, 1800), Image.Resampling.LANCZOS)
    summary.save(PROJECT_DOCS / "sync-run-summary.png", optimize=True, compress_level=9)


if __name__ == "__main__":
    main()
