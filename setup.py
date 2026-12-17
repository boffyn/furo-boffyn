from setuptools import setup, find_packages

setup(
    name="furo_boffyn",
    version="1.0.0",
    description="boffyn.dev-themed Furo Sphinx theme",
    packages=find_packages(),
    include_package_data=True,
    entry_points={
        "sphinx.html_themes": [
            "furo_boffyn = furo_boffyn",
        ]
    },
    install_requires=[
        "furo",
    ],
    package_data={
        "furo_boffyn": [
            "theme.toml",
            "*.html",
            "static/*",
            "static/**/*",
        ],
    },
)
