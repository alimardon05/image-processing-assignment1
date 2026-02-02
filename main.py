# TODO 1: Read image using PIL
# 1. Open the image "images/test_image.jpg" using PIL
# 2. Print the image type, size, and mode
# 3. Display the image

from PIL import Image
import matplotlib.pyplot as plt

img_pil = Image.open("test_image.jpg")

print(type(img_pil))
print(img_pil.size)
print(img_pil.mode)

plt.imshow(img_pil)
plt.axis("off")
plt.show()


# TODO 2: Convert PIL image to NumPy array
# Convert the PIL image to a NumPy array
# Print the array shape and data type

import numpy as np

img_np = np.array(img_pil)

print(img_np.shape)
print(img_np.dtype)


# TODO 3: Read image using matplotlib
# 1. Read the image using matplotlib.image.imread
# 2. Print its shape
# 3. Display it using plt.imshow

import matplotlib.image as mpimg

img_mpl = mpimg.imread("test_image.jpg")

print(img_mpl.shape)

plt.imshow(img_mpl)
plt.axis("off")
plt.show()


# TODO 4: Read image using scikit-image
# Convert the PIL image to a NumPy array
# Print the array shape and data type
from skimage import io, img_as_float

img_sk = io.imread("test_image.jpg")
img_float = img_as_float(img_sk)

print(img_float.min(), img_float.max())

plt.imshow(img_float)
plt.axis("off")
plt.show()


# TODO 5:
# 1. Read the image in grayscale and color using OpenCV
# 2. Convert the color image from BGR to RGB
# 3. Display the RGB image using matplotlib

import cv2

img_gray = cv2.imread("test_image.jpg", cv2.IMREAD_GRAYSCALE)
img_bgr = cv2.imread("test_image.jpg", cv2.IMREAD_COLOR)

img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

plt.imshow(img_rgb)
plt.axis("off")
plt.show()


# TODO 6: Canny edge detection
edges = cv2.Canny(img_gray, 100, 200)

plt.imshow(edges, cmap="gray")
plt.axis("off")
plt.show()


# Question: Why does Matplotlib treat images as NumPy arrays?
# Answer: Because Matplotlib is built on NumPy and images are represented as arrays.






