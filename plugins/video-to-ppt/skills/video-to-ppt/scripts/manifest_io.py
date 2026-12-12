"""Store bundled paths relative to the manifest and leave external paths intact."""
import json
from pathlib import Path


def output_ref(output, path):
    return path.relative_to(output) if path.is_relative_to(output) else path


def save_json(path, data):
    def encode(value):
        if isinstance(value, Path):
            return output_ref(path.parent, value).as_posix()
        raise TypeError(f'Cannot serialize {type(value).__name__}')

    path.write_text(json.dumps(data, default=encode, ensure_ascii=False, indent=2) + '\n')
