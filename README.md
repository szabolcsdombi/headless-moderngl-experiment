# Headless rendering with ModernGL

[![build](https://github.com/szabolcsdombi/headless-moderngl-experiment/actions/workflows/build.yml/badge.svg)](https://github.com/szabolcsdombi/headless-moderngl-experiment/actions/workflows/build.yml)

Render a 3D model to a [Pillow](https://github.com/python-pillow/Pillow) image without a window, using [ModernGL](https://github.com/moderngl/moderngl) 6.

![sitting](data/sitting.png)

## Install

ModernGL 6 needs Python 3.11 or newer.

```shell
apt install libegl1 libgl1 libgl1-mesa-dri xvfb xauth  # Debian, Ubuntu
pacman -S mesa xorg-server-xvfb                        # Arch
```

```shell
pip install -r requirements.txt
```

## Examples

All three render the same image, only the context creation differs. Run them from the repository root.

| Example | Context | Display server | Output |
| --- | --- | --- | --- |
| [egl.py](examples/egl.py) | ModernGL, EGL | no | `temp_egl.png` |
| [xvfb.py](examples/xvfb.py) | glcontext, GLX | Xvfb | `temp_xvfb.png` |
| [glcontext_loader.py](examples/glcontext_loader.py) | glcontext, EGL | no | `temp_glcontext.png` |

### EGL

Start here. No display server, no extra package for the context.

```shell
python examples/egl.py
```

```py
loader = moderngl.loader(headless=True)
moderngl.init(loader)
ctx = moderngl.get_context()
```

### xvfb-run

Xvfb is a virtual X server. [glcontext](https://github.com/moderngl/glcontext) creates a GLX context on it.
Only needed to render through X, `moderngl.loader(headless=True)` does not use the X server.

```shell
xvfb-run -a python examples/xvfb.py
```

```py
backend = glcontext.default_backend()(mode='standalone', glversion=330)
moderngl.init(backend)
ctx = moderngl.get_context()
```

### glcontext as an explicit loader

ModernGL 6 does not need [glcontext](https://github.com/moderngl/glcontext), but accepts any object with a `load_opengl_function(name)` method as a loader.
Useful to control the context creation, for example `device_index` selects the EGL device.

```shell
python examples/glcontext_loader.py
```

```py
backend = glcontext.get_backend_by_name('egl')(mode='standalone', glversion=330)
moderngl.init(backend)
ctx = moderngl.get_context()
```

## Tests

Runs every example and compares the output to [data/sitting.png](data/sitting.png).

```shell
python -m pytest tests
```
