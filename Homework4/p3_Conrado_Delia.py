##Python Assignment question No.3

##libraries/modules for assignment
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
##import sys

##part a: convert_bw() function
""" Write a function convert_bw(img) that takes an image ndarray with shape (height,width,3) and
dtype np.uint8 and returns the B/W (actually, grayscale) version of that image, also with shape
(height,width,3) and the same dtype.
"""
#creation of function convert_bw(): colored image to grayscale
def convert_bw(img):
    #getting average for the RGB values of the image
    avg = np.mean(img, axis=2)

    #going from average value to uint8
    avg_unit8 = avg.astype(np.uint8)

    #creating new dimension on top of value
    avg_dim = avg_unit8[:, :, np.newaxis]

    #computing bw image using broadcasting
    bw_img = np.broadcast_to(avg_dim, img.shape)

    #returning the new bw image
    return bw_img

##part b: modify image_gen() function
""" Modify the image_gen() function so that it takes just one image file name and the steps as
parameters and then it uses the B/W version of the original image to yield ndarray objects that are
intermediate images between the color version and the B/W version, just like in the original py file.
"""
def image_load(filename):
    return plt.imread(filename)

#modification of image_gen() function from orignal py file
def image_gen(file1, steps=30):
    # load the image file into ndarrays
    img_1 = image_load(file1)

    #using function from part a to convert color image to bw image
    img_2 = convert_bw(img_1)

    # go from img1 to img2 than back to img1. s varies from 0 to 1 and then back to 0:
    svalues = np.hstack([np.linspace(0.0, 1.0, steps), np.linspace(1.0, 0, steps)])

    # construct now the list of images, so that we don't have to repeat that later:
    images = [np.uint8(img_1 * (1.0 - s) + img_2 * s) for s in svalues]

    # get a  new image as a combination of img1 and img2
    while True:             # repeat all images in a loop
        for img in images:
            yield img 
##part c: Modify the remainder of the program accordingly in order to animate image transition from color to B/W
fig = plt.figure()
# create image plot and indicate this is animated. Start with an image.
im = plt.imshow(image_load("florida-keys-800-480.jpg"), interpolation='none', animated=False)

# the two images must have the same shape:
imggen = image_gen("florida-keys-800-480.jpg", steps=30)

# updatefig is called for each frame, each update interval:
def updatefig(*args):
    global imggen

    # get next image animation frame
    img_array = next(imggen)

    # set it. FuncAnimation will display it     
    im.set_array(img_array)

    return (im,)

# create animation object that will call function updatefig every 60 ms
ani = animation.FuncAnimation(fig, updatefig, interval=60, blit=False, cache_frame_data=False)
plt.title("Image transformation")
plt.show()

