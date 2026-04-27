import os
from setuptools import setup

HERE = os.path.abspath(os.path.dirname(__file__))
version = {}
with open(os.path.join(HERE, "JSONLibrary", "__version__.py"), encoding="utf8") as f:
    exec(f.read(), version)

requirements = [
    i.strip() for i in open("requirements.txt", encoding="utf8").readlines()
]

setup(
    name="robotframework-jsonlibrary",
    version=version["__version__"],
    description="robotframework-jsonlibrary is a Robot Framework "
    "test library for manipulating JSON Object. "
    "You can manipulate your JSON object using JSONPath",
    author="Traitanit Huangsri",
    author_email="traitanit.hua@gmail.com",
    url="https://github.com/nottyo/robotframework-jsonlibrary.git",
    packages=["JSONLibrary"],
    package_dir={"robotframework-jsonlibrary": "JSONLibrary"},
    install_requires=requirements,
    python_requires=">=3.10",
    include_package_data=True,
    keywords="testing robotframework json jsonschema jsonpath",
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Testing",
        "License :: Public Domain",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Framework :: Robot Framework :: Library",
    ],
)
