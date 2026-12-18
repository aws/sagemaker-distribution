from __future__ import absolute_import

import json
import os
import re
import subprocess

import pytest

pytestmark = pytest.mark.unit

ROOT_DIR = os.path.join(os.path.dirname(__file__), "..")

# install_prepackaged_extensions() lives in both Code Editor start scripts of
# every template that carries the stale-extension repair.
SCRIPT_PATHS = [
    os.path.join(ROOT_DIR, "template", "v5", minor, "dirs", "usr", "local", "bin", name)
    for minor in ("v5.0", "v5.1", "v5.2")
    for name in ("start-code-editor", "start-sagemaker-ui-code-editor")
]

# The two scripts name the folders differently; set both so either function resolves.
FOLDER_VARS = (
    "default_settings_folder",
    "container_server_data_folder",
    "persistent_settings_folder",
    "persistent_ebs_server_data_folder",
)


def _extract_function(script_path):
    with open(script_path) as f:
        text = f.read()
    match = re.search(r"^install_prepackaged_extensions\(\) \{\n.*?^\}\n", text, re.M | re.S)
    assert match, f"install_prepackaged_extensions not found in {script_path}"
    return match.group(0)


def _run(script_path, image_dir, volume_dir):
    env_lines = []
    for var in FOLDER_VARS:
        value = image_dir if var in ("default_settings_folder", "container_server_data_folder") else volume_dir
        env_lines.append(f'{var}="{value}"')
    program = "\n".join(env_lines + [_extract_function(script_path), "install_prepackaged_extensions"])
    subprocess.run(["bash", "-c", program], check=True, capture_output=True, text=True)


@pytest.fixture
def layout(tmp_path):
    """A new image with one pre-packaged extension and a volume upgraded from an old image."""
    image_dir = tmp_path / "image"
    (image_dir / "extensions" / "ms-python.python-2026.2.0").mkdir(parents=True)
    (image_dir / "extensions" / "ms-toolsai.jupyter-2024.5.0").mkdir()

    volume_dir = tmp_path / "volume"
    extensions = volume_dir / "extensions"
    extensions.mkdir(parents=True)
    # Link left behind by the old image; its target no longer exists.
    (extensions / "ms-python.python-2023.20.0").symlink_to(tmp_path / "old-image" / "ms-python.python-2023.20.0")
    # Link that is still valid in the new image.
    (extensions / "ms-toolsai.jupyter-2024.5.0").symlink_to(image_dir / "extensions" / "ms-toolsai.jupyter-2024.5.0")
    # Extension the user installed themselves.
    (extensions / "user.installed-1.0.0").mkdir()
    (extensions / "extensions.json").write_text(json.dumps([{"relativeLocation": "ms-python.python-2023.20.0"}]))
    return image_dir, volume_dir


@pytest.mark.parametrize("script_path", SCRIPT_PATHS)
class TestInstallPrepackagedExtensions:
    def test_first_start_links_all_prepackaged_extensions(self, script_path, tmp_path):
        image_dir = tmp_path / "image"
        (image_dir / "extensions" / "ms-python.python-2026.2.0").mkdir(parents=True)
        volume_dir = tmp_path / "volume"

        _run(script_path, image_dir, volume_dir)

        link = volume_dir / "extensions" / "ms-python.python-2026.2.0"
        assert link.is_symlink() and link.exists()

    def test_upgrade_removes_stale_links_and_links_new_extensions(self, script_path, layout):
        image_dir, volume_dir = layout
        extensions = volume_dir / "extensions"

        _run(script_path, image_dir, volume_dir)

        assert not os.path.lexists(extensions / "ms-python.python-2023.20.0")
        assert (extensions / "ms-python.python-2026.2.0").is_symlink()
        assert (extensions / "ms-python.python-2026.2.0").exists()
        assert (extensions / "ms-toolsai.jupyter-2024.5.0").exists()
        assert (extensions / "user.installed-1.0.0").is_dir()

    def test_upgrade_moves_stale_manifest_aside(self, script_path, layout):
        image_dir, volume_dir = layout

        _run(script_path, image_dir, volume_dir)

        assert not (volume_dir / "extensions" / "extensions.json").exists()
        backup = json.loads((volume_dir / "extensions.json.bak").read_text())
        assert backup == [{"relativeLocation": "ms-python.python-2023.20.0"}]

    def test_restart_without_stale_links_keeps_manifest(self, script_path, layout):
        image_dir, volume_dir = layout
        _run(script_path, image_dir, volume_dir)
        manifest = volume_dir / "extensions" / "extensions.json"
        manifest.write_text(json.dumps([{"relativeLocation": "ms-python.python-2026.2.0"}]))
        before = sorted(os.listdir(volume_dir / "extensions"))

        _run(script_path, image_dir, volume_dir)

        assert manifest.exists()
        assert sorted(os.listdir(volume_dir / "extensions")) == before
