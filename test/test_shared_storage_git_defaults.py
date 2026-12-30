from __future__ import absolute_import

import glob
import json
import os
import re
import shutil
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


SHARED_INCLUDE_FILE = "/etc/sagemaker-ui/git/shared-storage.gitconfig"
SHARED_DIRS = ("/home/sagemaker-user/shared", "/mnt/custom-file-systems")


def _extract_git_config_block(script_path):
    with open(script_path) as f:
        text = f.read()
    match = re.search(r"^_git_cfg_n=.*?^unset _git_cfg_n.*?\n", text, re.M | re.S)
    assert match, f"git config block not found in {script_path}"
    return match.group(0)


def _git_config_block(script_path, include_file, shared_dirs=SHARED_DIRS):
    # Point the block's fixed image paths at test paths.
    block = _extract_git_config_block(script_path)
    assert SHARED_INCLUDE_FILE in block and " ".join(SHARED_DIRS) in block
    return block.replace(SHARED_INCLUDE_FILE, include_file).replace(" ".join(SHARED_DIRS), " ".join(shared_dirs))


def _git_config_env(script_path, env, include_file):
    program = _git_config_block(script_path, include_file) + "env | grep '^GIT_CONFIG_' | sort\n"
    result = subprocess.run(["bash", "-c", program], check=True, capture_output=True, text=True, env=env)
    return dict(line.split("=", 1) for line in result.stdout.splitlines())


def _include_entries(first_index, include_file):
    entries = {}
    for index, shared_dir in enumerate(SHARED_DIRS, start=first_index):
        entries[f"GIT_CONFIG_KEY_{index}"] = f"includeIf.gitdir:{shared_dir}/**.path"
        entries[f"GIT_CONFIG_VALUE_{index}"] = include_file
    return entries


@pytest.fixture
def include_file(tmp_path):
    path = tmp_path / "shared-storage.gitconfig"
    path.write_text("[core]\n\thooksPath = /dev/null\n")
    return str(path)


@pytest.mark.parametrize("script_path", START_SCRIPTS)
def test_git_config_entries_set_when_none_exist(script_path, include_file):
    assert _git_config_env(script_path, {"PATH": os.environ["PATH"]}, include_file) == {
        "GIT_CONFIG_COUNT": "3",
        "GIT_CONFIG_KEY_0": "core.fsmonitor",
        "GIT_CONFIG_VALUE_0": "false",
        **_include_entries(1, include_file),
    }


@pytest.mark.parametrize("script_path", START_SCRIPTS)
def test_git_config_entries_appended_after_existing(script_path, include_file):
    env = {
        "PATH": os.environ["PATH"],
        "GIT_CONFIG_COUNT": "1",
        "GIT_CONFIG_KEY_0": "user.name",
        "GIT_CONFIG_VALUE_0": "someone",
    }
    assert _git_config_env(script_path, env, include_file) == {
        "GIT_CONFIG_COUNT": "4",
        "GIT_CONFIG_KEY_0": "user.name",
        "GIT_CONFIG_VALUE_0": "someone",
        "GIT_CONFIG_KEY_1": "core.fsmonitor",
        "GIT_CONFIG_VALUE_1": "false",
        **_include_entries(2, include_file),
    }


@pytest.mark.parametrize("script_path", START_SCRIPTS)
def test_git_config_count_not_a_number_is_reset(script_path, include_file):
    env = {"PATH": os.environ["PATH"], "GIT_CONFIG_COUNT": "x"}
    assert _git_config_env(script_path, env, include_file)["GIT_CONFIG_COUNT"] == "3"


@pytest.mark.parametrize("script_path", START_SCRIPTS)
def test_git_config_hooks_off_everywhere_when_include_file_missing(script_path, tmp_path):
    missing = str(tmp_path / "missing.gitconfig")
    assert _git_config_env(script_path, {"PATH": os.environ["PATH"]}, missing) == {
        "GIT_CONFIG_COUNT": "2",
        "GIT_CONFIG_KEY_0": "core.fsmonitor",
        "GIT_CONFIG_VALUE_0": "false",
        "GIT_CONFIG_KEY_1": "core.hooksPath",
        "GIT_CONFIG_VALUE_1": "/dev/null",
    }


@pytest.mark.parametrize("template_dir", TEMPLATE_DIRS)
def test_shared_storage_include_file_disables_hooks(template_dir):
    with open(os.path.join(template_dir, "dirs", SHARED_INCLUDE_FILE.lstrip("/"))) as f:
        text = f.read()
    assert re.search(r"^\[core\]\n\s*hooksPath = /dev/null$", text, re.M)


def _git(args, cwd, env):
    return subprocess.run(["git", *args], cwd=cwd, env=env, check=True, capture_output=True, text=True)


def _make_repo_with_hook(path, env, log):
    os.makedirs(path)
    _git(["init", "-q"], path, env)
    # A repo-local hooksPath must not win over the include.
    _git(["config", "core.hooksPath", ".git/hooks"], path, env)
    hook = os.path.join(path, ".git", "hooks", "pre-commit")
    with open(hook, "w") as f:
        f.write(f"#!/bin/sh\necho {os.path.basename(path)} >> {log}\n")
    os.chmod(hook, 0o755)


@pytest.mark.skipif(shutil.which("git") is None, reason="git not installed")
@pytest.mark.parametrize("script_path", START_SCRIPTS)
def test_git_hooks_run_in_home_repo_but_not_in_shared_repo(script_path, tmp_path):
    # gitdir: patterns are compared with the resolved repo path, so use a resolved temp dir.
    tmp_path = tmp_path.resolve()
    home = tmp_path / "home"
    mount = tmp_path / "mnt" / "custom-file-systems"
    (mount / "s3" / "shared").mkdir(parents=True)
    home.mkdir()
    (home / "shared").symlink_to(mount / "s3" / "shared")
    # The template's own include file; script_path is <template>/dirs/usr/local/bin/<script>.
    dirs_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(script_path))))
    include = os.path.join(dirs_dir, SHARED_INCLUDE_FILE.lstrip("/"))
    log = tmp_path / "hooks.log"

    env = {
        "PATH": os.environ["PATH"],
        "HOME": str(home),
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.com",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@example.com",
    }
    block = _git_config_block(script_path, include, (str(home / "shared"), str(mount)))
    result = subprocess.run(["bash", "-c", block + "env -0"], check=True, capture_output=True, text=True, env=env)
    env = dict(entry.split("=", 1) for entry in result.stdout.split("\0") if entry)

    shared_repo = str(home / "shared" / "project-repo")
    own_repo = str(home / "own-repo")
    _make_repo_with_hook(shared_repo, env, log)
    _make_repo_with_hook(own_repo, env, log)
    for repo in (shared_repo, own_repo):
        _git(["commit", "-q", "--allow-empty", "-m", "test"], repo, env)

    assert log.read_text().split() == ["own-repo"]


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
