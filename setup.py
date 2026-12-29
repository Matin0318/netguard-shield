from setuptools import setup, find_packages

setup(
    name="netguard-shield",
    version="1.0.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "customtkinter>=5.0.0",
        "darkdetect>=0.8.0",
        "pillow>=9.0.0",
    ],
    entry_points={
        "console_scripts": [
            "netguard=netguard.gui:main",
        ],
    },
    python_requires=">=3.8",
)
