from setuptools import find_packages, setup

# Avoid importing from the package during build (causes import errors
# when dependencies aren't yet installed). Read version from constants directly.
import re
import os

def get_version():
    """Extract version from constants.py without importing the module."""
    constants_path = os.path.join(
        os.path.dirname(__file__), "dremel3dpy", "helpers", "constants.py"
    )
    with open(constants_path, "r", encoding="utf-8") as f:
        content = f.read()
    major = re.search(r"MAJOR_VERSION\s*=\s*(\d+)", content).group(1)
    minor = re.search(r"MINOR_VERSION\s*=\s*(\d+)", content).group(1)
    patch = re.search(r"PATCH_VERSION\s*=\s*[\"']?([^\"'\n]+)[\"']?", content).group(1)
    return f"{major}.{minor}.{patch}"

PROJECT_NAME = "dremel3dpy"
PROJECT_AUTHOR = "Gustavo Stor"
PROJECT_EMAIL = "gus@storhub.io"
PROJECT_LICENSE = "MIT"
PROJECT_URL = "https://github.com/godely/dremel3dpy"
PROJECT_DESCRIPTION = "A Dremel 3D Printer Python Library running on Python 3"
PROJECT_LONG_DESCRIPTION = (
    "API for grabbing 3D Printer statistics "
    "and remote controlling a 3D20, 3D40 or "
    "3D45 model for operations such as resuming "
    "a print, pausing, canceling or starting a "
    "new print from either a file path or a URL."
)
PROJECT_CLASSIFIERS = [
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Operating System :: OS Independent",
    "Programming Language :: Python :: 3.9",
    "Topic :: Home Automation",
]
PROJECT_KEYWORDS = ["python", "dremel", "3d", "printer", "3d-printer"]

DESCRIPTION = "Dremel 3D Printer API"
LONG_DESCRIPTION = "API for grabbing statistics and pausing/resuming/canceling/starting a printing job on a 3D20, 3D40 or 3D45 model."

PACKAGES = find_packages(exclude=["tests", "tests.*"])

# Setting up
setup(
    # the name must match the folder name 'verysimplemodule'
    name=PROJECT_NAME,
    version=get_version(),
    description=PROJECT_DESCRIPTION,
    long_description=PROJECT_LONG_DESCRIPTION,
    author=PROJECT_AUTHOR,
    author_email=PROJECT_EMAIL,
    license=PROJECT_LICENSE,
    url=PROJECT_URL,
    platforms="any",
    py_modules=["dremel3dpy"],
    packages=PACKAGES,
    install_requires=[
        "decorator>=5.0",
        "imageio>=2.0",
        "imutils>=0.0",
        "requests>=2.0",
        "tqdm>=4.0",
        "validators>=0.0",
        "yarl>=1.0",
    ],
    keywords=PROJECT_KEYWORDS,
    classifiers=PROJECT_CLASSIFIERS,
)
