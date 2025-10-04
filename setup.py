from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="py_oceanwavetools",
    version="0.1.0",
    author="Javier García-Valdecasas",
    author_email="javiergvaldecasas@gmail.com",
    description="Python tools for ocean wave analysis including spectral and time series analysis",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/py-oceanwavetools",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering"
    ],
    python_requires=">=3.6",
    install_requires=[
        # Add your package dependencies here
        # 'numpy>=1.19.0',
        # 'pandas>=1.0.0',
    ],
)
