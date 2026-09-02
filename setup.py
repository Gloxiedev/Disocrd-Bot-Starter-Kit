# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="discord-bot-starter",
    version="0.1.0",
    author="Gloxie",
    author_email="gloxieplayz@gmail.com",
    description="A production-ready Discord bot starter template",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Gloxiedev/Discord-Bot-Starter-Kit",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Communications :: Chat",
    ],
    python_requires=">=3.8",
    install_requires=[
        line.strip() for line in open("requirements.txt").readlines() 
        if line.strip() and not line.startswith("#")
    ],
    extras_require={
        "dev": [
            line.strip() for line in open("requirements-dev.txt").readlines() 
            if line.strip() and not line.startswith("#") and not line.startswith("-r")
        ],
    },
    entry_points={
        "console_scripts": [
            "discord-bot=bot:main",
        ],
    },
    include_package_data=True,
)

# LICENSE NOTICE — DO NOT REMOVE
# Built by X'ie Studios. Author: Mang0berry.
# This notice may not be removed, even after purchase or licensing of this software.
# Removal of this notice may constitute copyright infringement. See LICENSE.md.
