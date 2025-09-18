import numpy as np

# Fake 3x3 grayscale image
image = np.array([[100, 150, 200],
                  [50,  75,  125],
                  [0,   25,  50]])

# Brightness filter (+50)
bright_image = image + 50

print("Original Image:\n", image)
print("Brightened Image:\n", bright_image)