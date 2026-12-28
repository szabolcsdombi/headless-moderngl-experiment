import math

import glcontext
import glm
import moderngl
import pywavefront
from PIL import Image, ImageOps

backend = glcontext.get_backend_by_name('egl')(mode='standalone', glversion=330)
moderngl.init(backend)
ctx = moderngl.get_context()
print(ctx.info['renderer'], ctx.info['version'])

size = (512, 512)
image = ctx.texture(size, 'rgba8unorm', multisampled=True)
depth = ctx.texture(size, 'depth24plus', multisampled=True)
resolved = ctx.texture(size, 'rgba8unorm')
framebuffer = ctx.framebuffer([image, depth])
framebuffer.clear_color = (0.0, 0.0, 0.0, 0.0)

ctx.shaders['sitting.vert'] = open('data/shader.vert').read()
ctx.shaders['sitting.frag'] = open('data/shader.frag').read()

model = pywavefront.Wavefront('data/sitting.obj')
material = next(iter(model.materials.values()))
vertex_buffer = ctx.buffer(glm.array(glm.float32, *material.vertices))

img = Image.open('data/wood.jpg').convert('RGBA')
texture = ctx.texture(img.size, 'rgba8unorm', img.tobytes(), levels=0)
texture.mipmaps()

pipeline = ctx.pipeline(
    'sitting.vert',
    'sitting.frag',
    samplers={'Texture': 0},
    uniforms={'Mvp': 'mat4'},
    vertex_array=ctx.vertex_array(vertex_buffer.bind('2f 3f 3f', 2, 1, 0)),
    framebuffer=framebuffer,
    resources=ctx.resources(samplers={0: ctx.sampler(texture)}),
    depth_test=True,
)

perspective = glm.perspective(math.radians(45.0), 1.0, 0.1, 1000.0)
lookat = glm.lookAt((-85.0, -180.0, 140.0), (0.0, 0.0, 65.0), (0.0, 0.0, 1.0))

pipeline['Mvp'] = (perspective * lookat).to_bytes()

ctx.reset_state()
framebuffer.clear()
pipeline.run()
ctx.copy_texture(image, resolved)

rendered = Image.frombytes('RGBa', size, resolved.read(), 'raw', 'RGBa', 0, -1).convert('RGBA')
background = ImageOps.colorize(Image.radial_gradient('L').resize(size), '#5a5f66', '#15171a').convert('RGBA')
Image.alpha_composite(background, rendered).save('temp_glcontext.png')

ctx.release('context')
backend.release()
