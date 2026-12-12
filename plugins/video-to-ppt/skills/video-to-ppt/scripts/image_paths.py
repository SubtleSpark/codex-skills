"""Keep bundled images relative to the manifest, external samples at their source."""
from pathlib import Path


def image_ref(output, image):
    path = Path(image)
    return path.relative_to(output).as_posix() if path.is_relative_to(output) else str(path)


def image_records(output, rows):
    return [dict(row, image=image_ref(output, row['image'])) for row in rows]
