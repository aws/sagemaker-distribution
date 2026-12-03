"""Runtime end-of-life report.

Checks that the foundation runtimes an image ships (Python, Node.js, OpenSSL, NumPy and the base
Ubuntu release) stay supported for the image's own support window, using the public
https://endoflife.date API. CUDA has no end-of-life feed, so it is listed for a manual check.

The report is informational: it prints a Markdown report for the PR comment and never raises, so a
network problem or a missing file never fails the build.
"""

import datetime
import json
import os
import re
import urllib.error
import urllib.request

from dateutil.relativedelta import relativedelta

from config import _image_generator_configs
from utils import create_markdown_table, get_dir_for_version, get_semver

EOL_API = "https://endoflife.date/api/{product}.json"
TIMEOUT_SECONDS = 30
SUPPORT_POLICY_FILE = "support_policy.md"

# env.out package name -> (endoflife.date product, number of version parts in a release cycle)
PACKAGE_PRODUCTS = {
    "python": ("python", 2),
    "nodejs": ("nodejs", 1),
    "openssl": ("openssl", 2),
    "numpy": ("numpy", 2),
}

UBUNTU_CODENAMES = {"focal": "20.04", "jammy": "22.04", "noble": "24.04"}

# Used when support_policy.md does not list the minor yet: a minor is supported 6 months, a major 12.
DEFAULT_SUPPORT_MONTHS = {"minor": 6, "major": 12}

ENV_OUT_LINE = re.compile(r"/([^/#\s]+)-([^-/#\s]+)-([^-/#\s]+)\.(conda|tar\.bz2)(#\S*)?\s*$")
POLICY_ROW = re.compile(r"^\|\s*(\d+)\.(\d+)\.x\s*\|[^|]*\|\s*([A-Za-z]+)\s+(\d+)\w*,\s*(\d{4})\s*\|")

STATUS_EXPIRED = "EXPIRED"
STATUS_RISK = "RISK"
STATUS_OK = "OK"
STATUS_MANUAL = "MANUAL"
STATUS_UNKNOWN = "UNKNOWN"


def _fetch_json(url):
    with urllib.request.urlopen(url, timeout=TIMEOUT_SECONDS) as response:
        return json.loads(response.read().decode("utf-8"))


def _parse_env_out(file_path):
    """Return {package name: version} from a micromamba explicit env.out file."""
    packages = {}
    if not os.path.isfile(file_path):
        return packages

    with open(file_path) as env_out:
        for line in env_out:
            match = ENV_OUT_LINE.search(line.strip())
            if match:
                packages[match.group(1)] = match.group(2)
    return packages


def _planned_end_of_support(version, today, policy_path=SUPPORT_POLICY_FILE):
    """Return (date, source): the minor's date from support_policy.md, else an estimate from today."""
    if os.path.isfile(policy_path):
        with open(policy_path) as policy:
            for line in policy:
                match = POLICY_ROW.match(line.strip())
                if match and (int(match.group(1)), int(match.group(2))) == (version.major, version.minor):
                    text = f"{match.group(3)[:3]} {match.group(4)} {match.group(5)}"
                    return datetime.datetime.strptime(text, "%b %d %Y").date(), "support_policy.md"

    kind = "major" if version.minor == 0 and version.patch == 0 else "minor"
    return today + relativedelta(months=DEFAULT_SUPPORT_MONTHS[kind]), f"estimated, {kind} support window"


def _eol_date(product, cycle, cache):
    """Return the cycle's end-of-life date, or None when it has no end of life yet."""
    if product not in cache:
        cache[product] = _fetch_json(EOL_API.format(product=product))

    for row in cache[product]:
        if str(row["cycle"]) == cycle:
            eol = row.get("eol")
            if eol is True:
                return datetime.date.min
            if not eol:
                return None
            return datetime.date.fromisoformat(eol)
    raise KeyError(f"cycle {cycle} not found for {product} on endoflife.date")


def _judge(eol, end_of_support, today):
    if eol is None:
        return STATUS_OK
    if eol <= today:
        return STATUS_EXPIRED
    if eol < end_of_support:
        return STATUS_RISK
    return STATUS_OK


def _format_eol(eol):
    if eol is None:
        return "not set"
    if eol == datetime.date.min:
        return "ended"
    return eol.isoformat()


def _ubuntu_release(tag):
    match = re.search(r"ubuntu(\d{2}\.\d{2})", tag)
    if match:
        return match.group(1)
    for codename, release in UBUNTU_CODENAMES.items():
        if tag.startswith(codename):
            return release
    return None


def _row(name, version, eol, status):
    return {"runtime": name, "version": version, "eol": eol, "status": status}


def _lookup_row(name, version, product, cycle, end_of_support, today, cache):
    try:
        eol = _eol_date(product, cycle, cache)
        return _row(name, version, _format_eol(eol), _judge(eol, end_of_support, today))
    except (urllib.error.URLError, OSError, ValueError, KeyError) as error:
        return _row(name, version, "-", f"{STATUS_UNKNOWN} ({error})")


def _build_rows(target_version, target_version_dir, end_of_support, today, cache):
    rows = []
    image_configs = _image_generator_configs[target_version.major]

    packages = {}
    for image_config in image_configs:
        image_type = image_config["image_type"]
        packages[image_type] = _parse_env_out(f"{target_version_dir}/{image_config['env_out_filename']}")
        if not packages[image_type]:
            rows.append(_row(image_config["env_out_filename"], "-", "-", f"{STATUS_UNKNOWN} (file missing or empty)"))

    for name, (product, parts) in PACKAGE_PRODUCTS.items():
        # The CPU and GPU images can resolve different versions, so check each one they ship.
        shipped = {}
        for image_type, image_packages in packages.items():
            if name in image_packages:
                shipped.setdefault(image_packages[name], []).append(image_type)

        for version, image_types in sorted(shipped.items()):
            label = name if len(shipped) == 1 else f"{name} ({', '.join(image_types)})"
            cycle = ".".join(version.split(".")[:parts])
            rows.append(_lookup_row(label, version, product, cycle, end_of_support, today, cache))

    base_tags = sorted({config["build_args"]["TAG_FOR_BASE_MICROMAMBA_IMAGE"] for config in image_configs})
    for tag in base_tags:
        release = _ubuntu_release(tag)
        if release:
            rows.append(
                _lookup_row(f"base image `{tag}`", f"Ubuntu {release}", "ubuntu", release, end_of_support, today, cache)
            )
        else:
            rows.append(_row(f"base image `{tag}`", "-", "-", f"{STATUS_MANUAL} (not an Ubuntu tag)"))

    cuda = packages.get("gpu", {}).get("cuda-version")
    if cuda:
        rows.append(_row("cuda (gpu)", cuda, "-", STATUS_MANUAL))

    return rows


def generate_runtime_eol_report(args):
    target_version = get_semver(args.target_patch_version)
    target_version_dir = get_dir_for_version(target_version)
    today = datetime.date.today()

    print(f"\n# Runtime End-of-Life Report: {target_version}\n")
    try:
        end_of_support, source = _planned_end_of_support(target_version, today)
        rows = _build_rows(target_version, target_version_dir, end_of_support, today, {})
    except Exception as error:  # the report is informational and must never fail the build
        print(f"Could not generate the runtime end-of-life report: {error}")
        return

    print(f"Planned end of support for {target_version.major}.{target_version.minor}.x: {end_of_support} ({source})\n")
    print(create_markdown_table(["Runtime", "Version", "End of life", "Status"], rows))
    print(
        "\n**EXPIRED**: past end of life, do not release with it. "
        "**RISK**: end of life comes before the image's planned end of support. "
        "**MANUAL**: no end-of-life feed; for CUDA, confirm the pytorch and tensorflow builds still target it "
        "and the GPU fleet's NVIDIA driver supports it. "
        "**UNKNOWN**: the lookup failed; check by hand. "
        "End-of-life dates from https://endoflife.date."
    )
