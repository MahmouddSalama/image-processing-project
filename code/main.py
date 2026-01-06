from image_processing import *

image=ImageProcessing("images\IMG-20231201-WA0003.jpg")

image.display_images(image.original_image)
image.edge_detection()
image.enhance_image()
image.plot_histogram()
image.image_smoothing(kernel_size=(11,11))
image.image_sharpening()

