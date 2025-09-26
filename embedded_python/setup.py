from setuptools import setup, find_packages

setup(
    name='embedded_python',
    version='0.1.0',
    description='Run MicroPython scripts from a virtual environment',
    author='Your Name',
    packages=find_packages(),
    include_package_data=True,
    entry_points={
        'console_scripts': [
            'embedded-python=embedded_python.runner:main',
        ],
    },
    package_data={
        'embedded_python': ['../bin/micropython']
    },
    install_requires=[],
)
