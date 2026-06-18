from setuptools import setup, find_packages

setup(
    name="vericore-automation-framework",
    version="1.0.0",
    description="A professional, production-ready Web Application Automation Testing Framework using Selenium, Playwright, and PyTest.",
    author="Antigravity Team",
    packages=find_packages(exclude=["tests*", "reports*", "screenshots*"]),
    python_requires=">=3.9",
    install_requires=[
        "pytest>=7.4.0",
        "pytest-xdist>=3.3.0",
        "pytest-html>=4.0.0",
        "pytest-rerunfailures>=12.0",
        "selenium>=4.15.0",
        "playwright>=1.40.0",
        "allure-pytest>=2.13.2",
        "python-dotenv>=1.0.0",
        "pyyaml>=6.0.1",
        "openpyxl>=3.1.2",
        "faker>=19.11.0",
        "loguru>=0.7.2",
        "webdriver-manager>=4.0.1",
        "requests>=2.31.0"
    ],
    classifiers=[
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Testing",
    ],
)
