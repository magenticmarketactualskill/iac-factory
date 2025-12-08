"""
Setup script for iac-factory package.
"""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="iac-factory",
    version="0.1.0",
    author="Manus AI",
    description="Define cloud infrastructure once, export to multiple IaC tools (Pulumi, AWS CDK) with automatic diagram generation",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/iac-factory",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Code Generators",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pulumi>=3.0.0",
        "aws-cdk-lib>=2.0.0",
        "constructs>=10.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=22.0.0",
            "mypy>=0.950",
        ],
    },
)
