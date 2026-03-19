from setuptools import setup, find_packages

setup(
    name="drv-rpa-tools",
    version="1.0.0",
    description="DRV RPA Tools - GPU Accelerated Batch Processing",
    author="DRV Claw Master",
    author_email="drv@mengbang.group",
    url="https://github.com/drv-ai/drv-rpa-tools",
    packages=find_packages(),
    install_requires=[
        "pillow>=10.0.0",
        "numpy>=1.24.0",
        "torch>=2.0.0",
        "torchvision>=0.15.0",
    ],
    extras_require={
        "dev": ["pytest"],
    },
    entry_points={
        "console_scripts": [
            "drv-image=drv_image.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
)
