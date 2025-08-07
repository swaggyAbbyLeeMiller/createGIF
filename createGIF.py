import imageio
from PIL import Image, ImageOps
import numpy as np

filenames = ['yesa2.png', 'yesa3.png']
images = []

ref_image = Image.open(filenames[0])
ref_image = ImageOps.exif_transpose(ref_image)  # Auto-rotate
ref_size = ref_image.size


for filename in filenames:
    img = Image.open(filename)
    img = ImageOps.exif_transpose(img)  
    img_resized = img.resize(ref_size).convert("RGBA")
    images.append(np.array(img_resized))


imageio.mimsave('yesa2.gif', images, duration= 170.0, loop=0)
