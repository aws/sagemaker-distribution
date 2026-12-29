from __future__ import absolute_import

import glob
import json
import os
import re
import subprocess

import pytest

pytestmark = pytest.mark.unit

ROOT_DIR = os.path.join(os.path.dirname(__file__), "..")


def _template_version(template_dir):
    return tuple(int(part) for part in os.path.basename(template_dir)[1:].split("."))


# Every v4 template from v4.3 on and every v5 template, so templates created later are covered too.
TEMPLATE_DIRS = sorted(
    (
        template_dir
        for template_dir in glob.glob(os.path.join(ROOT_DIR, "template", "v[45]", "v[45].*"))
        if _template_version(template_dir) >= (4, 3)
    ),
    key=_template_version,
)

START_SCRIPTS = [
    os.path.join(template_dir, "dirs", "usr", "local", "bin", name)
    for template_dir in TEMPLATE_DIRS
    for name in ("start-sagemaker-ui-code-editor", "start-sagemaker-ui-jupyter-server")
]


def _extract_git_config_block(script_path):
    with open(script_path) as f:
        text = f.read()
    match = re.search(r"^_git_cfg_n=.*?^unset _git_cfg_n\n", text, re.M | re.S)
    assert match, f"git config block not found in {script_path}"
    return match.group(0)


def _git_config_env(script_path, env):
    program = _extract_git_config_block(script_path) + "env | grep '^GIT_CONFIG_' | sort\n"
    result = subprocess.run(["bash", "-c", program], check=True, capture_output=True, text=True, env=env)
    return dict(line.split("=", 1) for line in result.stdout.splitlines())


@pytest.mark.parametrize("script_path", START_SCRIPTS)
def test_git_config_entries_set_when_none_exist(script_path):
    assert _git_config_env(script_path, {"PATH": os.environ["PATH"]}) == {
        "GIT_CONFIG_COUNT": "2",
        "GIT_CONFIG_KEY_0": "core.fsmonitor",
        "GIT_CONFIG_VALUE_0": "false",
        "GIT_CONFIG_KEY_1": "core.hooksPath",
        "GIT_CONFIG_VALUE_1": "/dev/null",
    }


@pytest.mark.parametrize("script_path", START_SCRIPTS)
def test_git_config_entries_appended_after_existing(script_path):
    env = {
        "PATH": os.environ["PATH"],
        "GIT_CONFIG_COUNT": "1",
        "GIT_CONFIG_KEY_0": "user.name",
        "GIT_CONFIG_VALUE_0": "someone",
    }
    assert _git_config_env(script_path, env) == {
        "GIT_CONFIG_COUNT": "3",
        "GIT_CONFIG_KEY_0": "user.name",
        "GIT_CONFIG_VALUE_0": "someone",
        "GIT_CONFIG_KEY_1": "core.fsmonitor",
        "GIT_CONFIG_VALUE_1": "false",
        "GIT_CONFIG_KEY_2": "core.hooksPath",
        "GIT_CONFIG_VALUE_2": "/dev/null",
    }


@pytest.mark.parametrize("script_path", START_SCRIPTS)
def test_git_config_count_not_a_number_is_reset(script_path):
    env = {"PATH": os.environ["PATH"], "GIT_CONFIG_COUNT": "x"}
    assert _git_config_env(script_path, env)["GIT_CONFIG_COUNT"] == "2"


@pytest.mark.parametrize("template_dir", TEMPLATE_DIRS)
def test_sagemaker_ui_machine_settings_disable_git_detection_for_shared(template_dir):
    settings_path = os.path.join(
        template_dir, "dirs", "etc", "code-editor", "code_editor_sagemaker_ui_machine_settings.json"
    )
    with open(settings_path) as f:
        settings = json.load(f)
    assert settings["git.autoRepositoryDetection"] is False
    assert settings["git.openRepositoryInParentFolders"] == "never"
    assert "shared" in settings["git.repositoryScanIgnoredFolders"]
    assert "/home/sagemaker-user/shared" in settings["git.ignoredRepositories"]

    with open(os.path.join(template_dir, "Dockerfile")) as f:
        dockerfile = f.read()
    assert (
        "cp /etc/code-editor/code_editor_sagemaker_ui_machine_settings.json "
        "/opt/amazon/sagemaker/sagemaker-ui-code-editor-server-data/data/Machine/settings.json"
    ) in dockerfile


@pytest.mark.parametrize("template_dir", TEMPLATE_DIRS)
def test_jupyterlab_git_excludes_shared(template_dir):
    config_path = os.path.join(
        template_dir, "dirs", "etc", "sagemaker-ui", "jupyter", "server", "jupyter_server_config.py"
    )
    with open(config_path) as f:
        config = f.read()
    assert 'c.JupyterLabGit.excluded_paths = ["shared", "shared/*"]' in config
