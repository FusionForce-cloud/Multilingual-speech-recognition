from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="multilingual-asr-xlsr",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@university.edu",
    description="Multilingual Automatic Speech Recognition using wav2vec2 XLS-R and Transformer",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/[YOUR_USERNAME]/multilingual-asr-xlsr",
    project_urls={
        "Bug Tracker": "https://github.com/[YOUR_USERNAME]/multilingual-asr-xlsr/issues",
        "Documentation": "https://github.com/[YOUR_USERNAME]/multilingual-asr-xlsr/blob/main/README.md",
        "Source Code": "https://github.com/[YOUR_USERNAME]/multilingual-asr-xlsr",
    },
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Multimedia :: Sound/Audio :: Speech",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
            "mypy>=0.950",
            "jupyter>=1.0.0",
        ],
        "notebooks": [
            "jupyter>=1.0.0",
            "ipywidgets>=7.6.0",
            "matplotlib>=3.5.0",
            "seaborn>=0.11.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "train-multilingual-asr=multilingual_asr:main",
        ],
    },
    include_package_data=True,
    keywords="speech-recognition multilingual asr wav2vec2 transformer deep-learning nlp",
    zip_safe=False,
)