from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

img = mpimg.imread(Path(__file__).with_name("image.jpg"))
plt.imshow(img)
plt.title("Sample Image")
plt.axis('off')
plt.show()
