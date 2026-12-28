import os

from setuptools import setup

about = {}
here = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(here, 'sc_google_maps_api', '__version__.py'), 'r', encoding='utf-8') as f:
    exec(f.read(), about)
with open(os.path.join(here, 'README.md'), 'r', encoding='utf-8') as f:
    readme = f.read()

setup(
    name='sc-google-maps-api',
    version=about['__version__'],
    description='Google Maps API client for Python: search places and get addresses, phones and ratings as JSON',
    long_description=readme,
    long_description_content_type='text/markdown',
    keywords='google maps, google maps api, google maps scraper, local business, hasdata, web scraping',
    project_urls={
        'Homepage': 'https://hasdata.com/apis/google-maps-search-api?utm_source=github&utm_medium=syndication&utm_campaign=google-maps-api-python',
        'Documentation': 'https://docs.hasdata.com/apis/google-maps/search?utm_source=github&utm_medium=syndication&utm_campaign=google-maps-api-python',
        'Source': 'https://github.com/HasData/google-maps-api-python',
    },
    author='HasData',
    author_email='info@hasdata.com',
    license='MIT',
    packages=['sc_google_maps_api'],
    classifiers=[
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Topic :: Software Development :: Libraries :: Python Modules',
    ],
    python_requires='>=3.8',
    install_requires=['requests'],
)
