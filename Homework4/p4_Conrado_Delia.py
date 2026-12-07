##Python Assignment question No.4

##libraries/modules for assignment
from fileinput import filename

from fileinput import filename

import numpy as np
import matplotlib.pyplot as plt

##part a: creation of function img_miniature()
""" function img_miniature(img, ……) that takes as parameters an image ndarray object img obtained from calling
function image_load(filename) and any other arguments you may consider necessary to be used to
customize the blurring (location and level). The img_miniature function returns a new image ndarray of
the same shape as img with the miniature effect applied to your desire, but with minimum three slices
of different blurring levels.
"""
def img_miniature(img, top_blur=31, bottom_blur=15):
    #height of the image
    h = img.shape[0]

    #calculating the height of each slice
    slice_h = h // 3

    #copy the original image
    new_img = img.copy()

    #creation the blurring grids
    top_w = np.ones((top_blur, top_blur))
    bottom_w = np.ones((bottom_blur, bottom_blur))

    #applying different levels of blurring
    top_img = img_blur(img, top_w)
    bottom_img = img_blur(img, bottom_w)

    #position of the bottom section
    bottom = 2 * slice_h

    #applying blur to the top section
    new_img[:slice_h] = top_img[:slice_h]

    #applying blur to the bottom section
    new_img[bottom:] = bottom_img[bottom:]

    #returning the image with new miniature effect
    return new_img

def image_load(filename):
    """Load an image file into an ndarray."""
    return plt.imread(filename)

def image_save(filename, img):
    """Save an image img into a file with a given name filename."""
    plt.imsave(filename, img)
    

def fmt_save_filename(origfilename, modif):
    """Format an image file name."""
    return "{}_{}.png".format(origfilename.split(".")[-2], modif)


def img_blur(img, weights):
    """ A faster implementation for weighted blurring with numpy.
    img is the image ndarray
    weights is the n x n matrix used for the convolution, i.e. the weights.
    """
    (h, w, _) = img.shape
    hoffsets = np.arange(weights.shape[1], dtype=np.int32) - int(weights.shape[1] / 2)
    voffsets = np.arange(weights.shape[0], dtype=np.int32) - int(weights.shape[0] / 2)
    sums = np.zeros(img.shape, dtype=np.float64)
    total_weight = 0
    for i in voffsets:
        for j in hoffsets:
            # print(i + int(weights.shape[0] / 2), j + int(weights.shape[1] / 2))
            weight = weights[i + int(weights.shape[0] / 2), j + int(weights.shape[1] / 2)] 
            total_weight += weight

            # slice ranges for img and for the blurred image array, sums
            tsum = (max(0, i),min(h + i, h), max(0,j), min(w+j, w))
            ta = (max(0,-i), min(h, h-i), max(0, -j), min(w-j,w))
            (sr0, sr1, sc0, sc1) = tsum
            (ar0, ar1, ac0, ac1) = ta

            # update weighted sum with the current slice and current weight:
            sums[sr0:sr1, sc0:sc1] += img[ar0:ar1, ac0:ac1].astype(np.float64) * weight

    # scale each pixel value by 1/total_weight
    b = (sums / total_weight).astype(np.uint8)  # convert pixel values to uint8

    return b

##part b: main functoin to load picture
""" Write a function main() that loads a picture from a file with image_load(filename) into an object
img, applies function img_miniature(img, ……) to the loaded photo, and then saves the resulting
photograph with the miniature effect to a new file with function image_save(filename, img)
"""

#main function for picture loading to apply miniature effect and save to new file
def main():
    #loading the image
    fn = "web programming project_mental health support photo.jpg"
    img = image_load(fn)

    #applying miniature effect to the image
    mini_img_effect = img_miniature(img, top_blur=31, bottom_blur=15)

    #saving the new image with miniature effect
    saved_img = fmt_save_filename(fn, "miniature effect test")

    image_save(saved_img, mini_img_effect)

    print("File {} saved to {}.".format(fn, saved_img))

#testing main function
if __name__ == "__main__":
    main()