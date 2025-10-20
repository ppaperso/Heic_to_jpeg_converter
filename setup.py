"""
Configuration d'installation pour le convertisseur HEIC vers JPEG
"""

from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

with open("docs/README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="heic-to-jpeg-converter",
    version="2.0",
    author="Augment Agent",
    description="Convertisseur HEIC vers JPEG avec traitement parallèle et logging complet",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/heic-to-jpeg-converter",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Multimedia :: Graphics :: Graphics Conversion",
    ],
    python_requires=">=3.7",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "heic-to-jpeg=src.run_with_config:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)

