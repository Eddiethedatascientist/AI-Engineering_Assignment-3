from PIL import Image, ImageDraw
class Canvas:
    def __init__(self, width=200, height=200, background="#87CEEB", mode="RGB", image_format="PNG"):
        #Place attributes to the object
        self.width = width
        self.height = height
        self.background = background
        self.mode = mode
        self.image_format = image_format
        #Create a new image
        self.image = Image.new(self.mode, (self.width, self.height), self.background)
        self.draw = ImageDraw.Draw(self.image)
    
    def clear(self):
        """
        Create a brand new image with the given parameters, and make that image ready to be drawn
        """
        self.image = Image.new(self.mode, (self.width, self.height), self.background)
        self.draw = ImageDraw.Draw(self.image)
    
    def save(self, file_name):
        """
        Save the image to PNG format
        """
        self.image.save(file_name, format=self.image_format)
        