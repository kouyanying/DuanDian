from setuptools import find_packages
from setuptools import setup

setup(
    name='alicia_duo_driver',
    version='0.1.0',
    packages=find_packages(
        include=('alicia_duo_driver', 'alicia_duo_driver.*')),
)
