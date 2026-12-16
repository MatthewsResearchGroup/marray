# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
#
import os, subprocess
# import sys
# sys.path.insert(0, os.path.abspath('.'))

subprocess.call('doxygen', shell=True)

# Doxygen 1.18 emits <sectiondef kind=""> for hidden friends tagged @ingroup
# (e.g. range_t's operators), which violates its own compound.xsd. Breathe 5
# validates kinds strictly and aborts on it, so relabel those sections as
# friends. This is a no-op once doxygen stops emitting the empty kind.
import glob
for xml in glob.glob('doxygen/xml/*.xml'):
    with open(xml, encoding='utf-8') as f:
        text = f.read()
    if '<sectiondef kind="">' in text:
        with open(xml, 'w', encoding='utf-8') as f:
            f.write(text.replace('<sectiondef kind="">', '<sectiondef kind="friend">'))

# -- Project information -----------------------------------------------------

project = 'MArray'
copyright = '2021, Devin Matthews'
author = 'Devin Matthews'


# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
    'breathe',
#    'exhale',
    'myst_parser'
]

# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# Setup the breathe extension
breathe_projects = {
    "MArray": "doxygen/xml"
    }
breathe_default_project = "MArray"
breathe_default_members = ('members',)

# Setup the exhale extension
#exhale_args = {
    # These arguments are required
#    "containmentFolder":     "./api",
#    "rootFileName":          "api.rst",
#    "doxygenStripFromPath":  "..",
    # Heavily encouraged optional argument (see docs)
#    "rootFileTitle":         "API Reference",
    # Suggested optional arguments
#    "createTreeView":        True,
    # TIP: if using the sphinx-bootstrap-theme, you need
    # "treeViewIsBootstrap": True,
#    "exhaleExecutesDoxygen": True,
#    "exhaleUseDoxyfile": True
#}

# Tell sphinx what the primary language being documented is.
#primary_domain = 'cpp'

# Tell sphinx what the pygments highlight language should be.
#highlight_language = 'cpp'

# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = 'sphinx_rtd_theme'
