#HEIC to JPG image format batch conversion script for Python 3. Tested on Windows 10.
#You will need to have ImageMagick installed: https://www.imagemagick.org/

import os, subprocess

directory = 'C:\\Users\\Path'

for filename in os.listdir(directory):
    if filename.lower().endswith(".heic"): 
        file_path = os.path.join(directory, filename)
        print('Converting %s...' % file_path)

        subprocess.run(["magick", "%s" % file_path, "%s" % (file_path[0:-5] + '.jpg')])
        continue
