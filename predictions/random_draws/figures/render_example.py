"""Render the eval example locally with Chrome or Chromium and Pillow."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os, shutil, subprocess
from PIL import Image, ImageChops
here = Path(__file__).resolve().parent
chrome = os.environ.get('CHROME') or shutil.which('chromium') or shutil.which('google-chrome') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
with TemporaryDirectory() as tmp:
    page = Path(tmp) / 'example.png'
    subprocess.run([chrome, '--headless', '--disable-background-networking', '--disable-sync',
                    '--no-first-run', '--disable-gpu', '--no-default-browser-check',
                    '--user-data-dir='+tmp, '--force-device-scale-factor=2', '--window-size=1210,1100',
                    '--screenshot='+str(page), (here/'figure2.html').as_uri()], check=True, timeout=45)
    image = Image.open(page).convert('RGB')
    x,y,right,bottom = ImageChops.difference(image, Image.new('RGB',image.size,'white')).getbbox()
    assert bottom < image.height and right < image.width
    image = image.crop((x-16,y-16,right+16,bottom+16))
    h = round(1600*image.height/image.width)
    image.resize((1600,h),Image.Resampling.LANCZOS).quantize(256).save(here/'figure2.png',optimize=True)
