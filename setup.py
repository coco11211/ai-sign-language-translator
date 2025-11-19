"""
AI Sign Language Translator - Setup Script
Production-ready Windows 11 application
"""

from setuptools import setup, find_packages
import os

# Read the contents of README file
this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

setup(
    name="ai-sign-language-translator",
    version="1.0.0",
    author="AI Sign Language Team",
    description="Production-ready AI Sign Language Translator for Windows 11",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/coco11211/ai-sign-language-translator",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    include_package_data=True,
    python_requires=">=3.10",
    install_requires=[
        "PyQt6>=6.6.1",
        "mediapipe>=0.10.9",
        "tensorflow>=2.15.0",
        "opencv-python>=4.9.0",
        "numpy>=1.24.3",
        "scikit-learn>=1.3.2",
        "Pillow>=10.2.0",
        "pyyaml>=6.0.1",
        "python-dotenv>=1.0.0",
        "loguru>=0.7.2",
        "pywin32>=306; sys_platform == 'win32'",
        "psutil>=5.9.8",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.4",
            "pytest-qt>=4.3.1",
            "pytest-cov>=4.1.0",
            "pyinstaller>=6.3.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "ai-sign-translator=ai_sign_translator.main:main",
        ],
        "gui_scripts": [
            "ai-sign-translator-gui=ai_sign_translator.main:main",
        ],
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: Microsoft :: Windows :: Windows 11",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Multimedia :: Video",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
)
