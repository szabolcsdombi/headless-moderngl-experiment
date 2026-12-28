import subprocess
import sys

import pytest
from PIL import Image, ImageChops, ImageStat


@pytest.mark.parametrize('command, output', [
    ([sys.executable, 'examples/egl.py'], 'temp_egl.png'),
    (['xvfb-run', '-a', sys.executable, 'examples/xvfb.py'], 'temp_xvfb.png'),
    ([sys.executable, 'examples/glcontext_loader.py'], 'temp_glcontext.png'),
])
def test_example(command, output, monkeypatch):
    monkeypatch.delenv('DISPLAY', raising=False)
    subprocess.run(command, check=True)
    diff = ImageChops.difference(Image.open(output), Image.open('data/sitting.png'))
    assert max(ImageStat.Stat(diff).mean) < 2.0
