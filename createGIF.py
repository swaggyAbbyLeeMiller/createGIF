import imageio
from PIL import Image
import numpy as np

filenames = ['yesa4.png', 'yesa3.png']
images = []


ref_image = Image.open(filenames[0])
ref_size = ref_image.size

for filename in filenames:
    img = Image.open(filename).convert("RGBA")
    img_resized = img.resize(ref_size)
    images.append(np.array(img_resized))

imageio.mimsave('yesa1.gif', images, duration= 0.5, loop=0)
