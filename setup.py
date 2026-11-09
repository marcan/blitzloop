#!/usr/bin/env python
import os
import sys

from setuptools import setup, find_packages
from setuptools.extension import Extension

import pkgconfig
from Cython.Build import cythonize

if not pkgconfig.exists('jack'):
    raise RuntimeError('jack is required but not found')

extensions=[
    Extension('blitzloop._audio',
        ['blitzloop/_audio.pyx'], libraries=['jack']),
]
extensions=cythonize(extensions, force=True)
pkgconfig.configure_extension(extensions[0], 'jack')
# res_files = []
# for dirpath, dirname, files in os.walk('blitzloop/res'):
#     for fn in files:
#         res_files.append(os.path.join(dirpath, fn))
# print res_files

setup(
        name='blitzloop',
        version='0.1',
        packages=find_packages(),
        ext_modules=extensions,
        entry_points={
            'console_scripts': [
                'blitzloop = blitzloop.main:entry',
                'blitzloop-single = blitzloop.play:entry',
            ]
        },
        setup_requires=['cython', 'pkgconfig'],
        install_requires=[
            'ConfigArgParse',
            'Pillow',
            'bottle',
            'freetype-py',
            'numpy',
            'paste',
            'pympv>=0.6.0',
            'pyopengl',
            'jaconv',
            'glfw',
        ],
        include_package_data=True,
        zip_safe=False,
)
