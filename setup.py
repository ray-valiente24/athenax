from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    description = f.read()

setup(
    name="athenax",
    version="1.0.0",
    author="Pizeltray Studios",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        # No Requirements
    ],
    entry_points={
        "console_scripts": [
            "athenax = athenax:cli",
        ],
    },
    long_description=description,
    long_description_content_type="text/markdown",
)