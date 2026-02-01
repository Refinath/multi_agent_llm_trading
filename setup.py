from setuptools import setup, find_packages

setup(
    name="multi-agent-llm-trading",
    version="0.1.0",
    description="A simple multi-agent trading simulator powered by open LLMs",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="Your Name",
    python_requires=">=3.9",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    include_package_data=True,
    install_requires=[
        "torch>=2.1",
        "transformers>=4.35",
        "pandas>=1.5",
        "numpy>=1.24",
        "matplotlib>=3.7",
        "tqdm>=4.66",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
