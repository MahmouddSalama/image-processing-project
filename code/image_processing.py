import cv2
import matplotlib.pyplot as plt
import numpy as np

class ImageProcessing:
    
    def __init__(self,imagePath) -> None:
        self.imagePath=imagePath
        self.original_image = cv2.imread(self.imagePath)
        self.gray_image = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2GRAY)
        
        
    def enhance_image(self):
        equalized_image = cv2.equalizeHist(self.gray_image)
        plt.figure(figsize=(10, 5))
        plt.subplot(1, 2, 2)
        plt.title('Enhanced Image')
        plt.imshow(equalized_image, cmap='gray')
        plt.axis('off')
        plt.show()
        return equalized_image
    
    def edge_detection(self):
        edges = cv2.Canny(self.gray_image, 250, 250)  
        plt.figure(figsize=(10, 5))
        plt.subplot(1, 2, 2)
        plt.title('Edge Detection')
        plt.imshow(edges, cmap='gray')
        plt.axis('off')

        plt.show()
        return edges

    
    def image_smoothing(self, kernel_size=(5, 5)):
        original_image = cv2.imread(self.imagePath)
        smoothed_image = cv2.GaussianBlur(original_image, kernel_size, 0)
        plt.figure(figsize=(10, 5))
        plt.subplot(1, 2, 2)
        plt.title('Smoothed Image')
        plt.imshow(cv2.cvtColor(smoothed_image, cv2.COLOR_BGR2RGB))
        plt.axis('off')
        plt.show()
        return smoothed_image
    
    
    
    def plot_histogram(self):

        hist = cv2.calcHist([self.gray_image], [0], None, [256], [0, 256])
        plt.figure(figsize=(8, 5))
        plt.title('Histogram')
        plt.xlabel('Pixel Value')
        plt.ylabel('Frequency')
        plt.plot(hist, color='black')

        plt.show()
        return hist
    
    def image_sharpening(self):

        laplacian = cv2.Laplacian(self.gray_image, cv2.CV_64F)
        sharpened_image = self.gray_image - 0.5 * laplacian
        sharpened_image = np.clip(sharpened_image, 0, 255).astype(np.uint8)
        plt.figure(figsize=(10, 5))
        plt.subplot(1, 2, 2)
        plt.title('Sharpened Image')
        plt.imshow(sharpened_image, cmap='gray')
        plt.axis('off')

        plt.show()
        
    def perform_erosion(self, image=None, kernel_size=(5, 5), iterations=1):
        kernel = np.ones(kernel_size, np.uint8)
        erosion_result = cv2.erode(image, kernel, iterations=iterations)
        return erosion_result
    
    def perform_dilation(self, image=None,kernel_size=(5, 5), iterations=1):
        
        kernel = np.ones(kernel_size, np.uint8)
        dilation_result = cv2.dilate(image, kernel, iterations=iterations)
        return dilation_result

    def perform_opening(self, image=None,kernel_size=(5, 5), iterations=1):
        
        kernel = np.ones(kernel_size, np.uint8)
        opening_result = cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel, iterations=iterations)
        return opening_result

    def perform_closing(self,image=None, kernel_size=(5, 5), iterations=1):
      
        kernel = np.ones(kernel_size, np.uint8)
        closing_result = cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel, iterations=iterations)
        return closing_result
    
    
    def display_images(self, image):
        plt.figure(figsize=(10, 5))
        plt.subplot(1, 2, 2)
        plt.imshow(image, cmap='gray')
        plt.axis('off')
        plt.show()
    
    
        