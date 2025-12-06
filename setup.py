#!/usr/bin/env python3
"""
Setup script for minigencpp package.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="minigencpp",
    version="0.1.0",
    author="Ben",
    description="Mini ROS C++ Message Generator - Generates miniroscpp-compatible C++ headers from ROS message files",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/minigencpp",  # Update with actual URL
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Code Generators",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=[
        # No external dependencies required
    ],
    entry_points={
        "console_scripts": [
            "minigencpp=minigencpp.__main__:main",
        ],
    },
    keywords="ros robotics c++ code-generation message-generator",
)
