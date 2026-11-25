#!/usr/bin/python
import os
import sys
import re
import glob
from subprocess import call

# Run this script to update the wiki contents with updates
# to gunnshow link help pages.
#
# Since GitHub only displays .html files as raw text and
# doesn't allow the html to be rendered, we rename them
# .md.  Markdown honors most of the html tags in the original
# files and renders them properly.  We fix a few more.
#
# This script:
#
# - Updates the gunns.wiki/images (.png) and gunns.wiki/pages/links (.md) folders with
#   the GunnShow link help page .html and .png files from:
#     /users/gunns/gunns/gunnshow/docs/shapes/
#
# - Converts the .html to .md and reformats some tags to work
#   in the GitHub wiki.

# For any tag like: <a href = "GunnsThermalPanel.html">GunnsThermalPanel</a> that DOESN'T
# have http in the URL, replace it with [[GunnsThermalPanel]]
# For any <a href ...>Source Code</a> tag, remove it
def replaceAhref(line):
    lineout = line
    m = re.findall(r"<a([^<]+)</a>", line)
    for n in m:
        if not 'http' in n:
            if 'Source Code' in n:
                lineout = lineout.replace('<a'+n+'</a>', '')
            elif '.html' in n:
                idxQuote = n.index('\"')
                idxDot = n.index('.html')
                r = n[:idxDot]
                l = r[idxQuote+1:]
                fix = '[['+l+']]'
                lineout = lineout.replace('<a'+n+'</a>', fix)
    return lineout

# For any <img src="...> tag, insert images/ into its path
def fixImg(line):
    lineout = line
    if '<img src=' in line:
        idx = line.index('\"')
        lineout = line[:idx+1] + 'images/' + line[idx+1:]
    return lineout

# Main script:
call("cp /users/gunns/gunns/gunnshow/docs/shapes/*.png ../images", shell=True)

for filename in glob.glob('/users/gunns/gunns/gunnshow/docs/shapes/*.html'):
    pathname, extension = os.path.splitext(filename)
    base = os.path.basename(pathname)
    with open('../pages/links/'+base+'.md', 'w') as fout:
        with open(filename, 'r') as fin:
            for line in fin:
                line = replaceAhref(line)
                line = fixImg(line)
                fout.write(line)
