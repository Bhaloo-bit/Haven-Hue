from pathlib import Path
from PIL import Image, ImageOps

IMAGE_DIR = Path(__file__).resolve().parent.parent / "public/images"

QUALITY = 85
MAX_WIDTH = 1920

for file in IMAGE_DIR.rglob("*"):

    if file.suffix.lower() not in [".jpg", ".jpeg", ".png"]:
        continue

    output = file.with_suffix(".webp")

    with Image.open(file) as image:

        image = ImageOps.exif_transpose(image)

        if image.width > MAX_WIDTH:
            height = round(
                image.height * MAX_WIDTH / image.width
            )

            image = image.resize(
                (MAX_WIDTH, height),
                Image.Resampling.LANCZOS
            )

        image.save(
            output,
            "WEBP",
            quality=QUALITY,
            method=6
        )

    old_size = file.stat().st_size / 1024
    new_size = output.stat().st_size / 1024

    print(
        f"{file.name}: "
        f"{old_size:.2f} KB -> {new_size:.2f} KB"
    )

print("Image optimization completed!")