"""
The package setup.
"""

import configparser
import os
import re
import site
import sys

from setuptools import find_packages, setup

site.ENABLE_USER_SITE = "--user" in sys.argv

VERSION = os.environ.get("VERSION", "1.0")
# For non released builds (feature branch, pull request) tag-publish sets VERSION to the
# branch or pull request name, which is not a valid PEP 440 version and makes twine check
# fail. Convert such values to a valid local development version.
if not re.match(
    r"^\d+(\.\d+)*((a|b|rc|\.dev|\.post)\d+)*(\+[0-9A-Za-z.]+)?$",
    VERSION,
):
    VERSION = "0.0.0.dev0+" + (re.sub(r"[^0-9A-Za-z.]+", ".", VERSION).strip(".") or "local")
HERE = os.path.abspath(os.path.dirname(__file__))

config = configparser.ConfigParser()
config.read(os.path.join(HERE, "Pipfile"))
INSTALL_REQUIRES = [
    pkg.strip('"') + version.strip('"') for pkg, version in config["packages"].items() if pkg != "setuptools"
]


def long_description() -> str:
    """
    Get the long description from README.md file.
    """
    try:
        with open("README.md", encoding="utf-8") as readme_file:
            return readme_file.read()
    except FileNotFoundError:
        return ""


setup(
    name="c2cciutils",
    version=VERSION,
    description="Common utilities for Camptocamp CI",
    long_description=long_description(),
    long_description_content_type="text/markdown",
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: Console",
        "Operating System :: OS Independent",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3.7",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: GIS",
        "Typing :: Typed",
    ],
    keywords="ci",
    author="Camptocamp",
    author_email="info@camptocamp.com",
    url="https://github.com/camptocamp/c2cciutils",
    license="FreeBSD",
    packages=find_packages(exclude=["tests", "docs"]),
    install_requires=INSTALL_REQUIRES,
    entry_points={
        "console_scripts": [
            "c2cciutils = c2cciutils.scripts.main:main",
            "c2cciutils-checks = c2cciutils.scripts.checks:main",
            "c2cciutils-audit = c2cciutils.scripts.audit:main",
            "c2cciutils-publish = c2cciutils.scripts.publish:main",
            "c2cciutils-clean = c2cciutils.scripts.clean:main",
            "c2cciutils-google-calendar = c2cciutils.publish:main_calendar",
            "c2cciutils-k8s-install = c2cciutils.scripts.k8s.install:main",
            "c2cciutils-k8s-db = c2cciutils.scripts.k8s.db:main",
            "c2cciutils-k8s-wait = c2cciutils.scripts.k8s.wait:main",
            "c2cciutils-k8s-logs = c2cciutils.scripts.k8s.logs:main",
            "c2cciutils-pin-pipenv = c2cciutils.scripts.pin_pipenv:main",
            "c2cciutils-docker-logs = c2cciutils.scripts.docker_logs:main",
            "c2cciutils-trigger-image-update = c2cciutils.scripts.trigger_image_update:main",
        ],
    },
    package_data={
        "c2cciutils": [
            "*.graphql",
            "*.json",
            "*.js",
            "node_modules/*/package.json",
            "node_modules/*/*.js",
            "node_modules/*/src/*.js",
            "node_modules/*/src/*/*.js",
            "node_modules/*/src/*/*/*.js",
            "node_modules/*/lib/*.js",
        ]
    },
)
