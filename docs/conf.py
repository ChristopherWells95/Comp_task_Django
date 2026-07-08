"""Sphinx configuration for the Band Website project documentation."""

import os
import sys
import django

# Make the project importable and configure Django so autodoc can import
# the models, views and other modules without raising
# ``ImproperlyConfigured``.
sys.path.insert(0, os.path.abspath('..'))
os.environ['DJANGO_SETTINGS_MODULE'] = 'band_website.settings'
django.setup()

# -- Project information -----------------------------------------------------
project = 'Band Website'
copyright = '2026, Christopher Wells'
author = 'Christopher Wells'
release = '1.0'

# -- General configuration ---------------------------------------------------
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# -- Options for HTML output -------------------------------------------------
html_theme = 'alabaster'
html_static_path = ['_static']
