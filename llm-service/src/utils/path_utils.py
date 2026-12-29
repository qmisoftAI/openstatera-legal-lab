# Legal Reasoning Lab: modified 2026-12-29; offline runtime paths. See FORK-CHANGES.md.
import os
from pathlib import Path


def get_project_root(split_at: str = "src") -> str:
    """
    Returns the path to the project root. This function splits the path to
    this module file at the directory (or directories) specified by the
    `split_at` parameter.

    #### Parameters
    - `split_at`: A string at which to split the path. This should be a path
        component immediately following the root directory.
    """
    return str(Path(__file__).resolve().parents[2])


def get_data_dir():
    return os.environ.get("RTR_DATA_DIR", str(Path(get_project_root()) / "data"))


def runtime_dir(kind):
    names = {"indices": "RTR_INDEX_DIR", "logs": "RTR_LOG_DIR", "power": "RTR_POWER_DIR"}
    return os.environ.get(names[kind], str(Path(get_project_root()) / "runtime" / kind))
