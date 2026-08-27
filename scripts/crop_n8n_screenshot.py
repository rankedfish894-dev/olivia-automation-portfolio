from pathlib import Path
from PIL import Image

source = Path('/home/ubuntu/screenshots/tissuepaper_app_n8n__2026-08-27_18-28-36_7956.webp')
target = Path('/home/ubuntu/olivia-automation-portfolio/screenshots/community-operations-n8n-canvas.png')
image = Image.open(source).convert('RGB')
# Focus on the canvas while retaining the n8n workflow title and controls.
crop = image.crop((0, 70, image.width, 730))
crop.save(target, format='PNG', optimize=True)
print(target)
