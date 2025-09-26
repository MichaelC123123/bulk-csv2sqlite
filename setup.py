# -*- coding: utf-8 -*-

from setuptools import setup, find_packages


with open('README.rst') as f:
    readme = f.read()

with open('LICENSE') as f:
    license = f.read()

setup(
    name='bulk-csv2sqlite',
    version='0.1.0',
    description='Import data in bulk from a collection of CSV files into a sqlite database',
    long_description=readme,
    author='Michael Cohen',
    author_email='mc6d63@proton.me',
#    url='https://github.com/michaelcohen/bulk-csv2sqlite',
    license=license,
    packages=find_packages(exclude=('tests', 'docs'))
)
