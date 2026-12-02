from setuptools import setup, find_packages

setup(
    name='mlq_pipelines',
    version='0.1.0',
    packages=find_packages(),
    extras_require={"images": ["requests>=2.34.2", "Pillow>=13.0.0"]},
)
