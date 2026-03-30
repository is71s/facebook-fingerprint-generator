from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="facebook-fingerprint-generator",
    version="1.0.0",
    author="Haider",
    author_email="", 
    description="Advanced Facebook device fingerprint generator with realistic profiles",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/haider/facebook-fingerprint-generator",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=[],
    keywords="facebook, fingerprint, user-agent, device-id, android, realistic",
    project_urls={
        "Bug Reports": "https://github.com/haider/facebook-fingerprint-generator/issues",
        "Source": "https://github.com/haider/facebook-fingerprint-generator",
        "Telegram": "https://t.me/is71s",
    },
)