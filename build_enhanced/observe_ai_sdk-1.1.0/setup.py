"""
Setup script for Observe.AI SDK v1.1.0 - Enhanced Edition
"""

try:
    from setuptools import setup, find_packages
except ImportError:
    from distutils.core import setup
    def find_packages():
        return ["observe_ai_sdk"]

setup(
    name="observe-ai-sdk",
    version="1.1.0",
    description="Professional LLM Observability Platform with Interactive HTML Reports",
    author="Observe.AI Team",
    author_email="support@observe.ai",
    packages=find_packages(),
    python_requires=">=3.8",
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: System :: Monitoring",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    keywords="llm observability analytics ai monitoring dashboard cost-tracking",
    project_urls={
        "Documentation": "https://github.com/observe-ai/observe-ai-sdk",
        "Source": "https://github.com/observe-ai/observe-ai-sdk",
        "Tracker": "https://github.com/observe-ai/observe-ai-sdk/issues",
    },
)
