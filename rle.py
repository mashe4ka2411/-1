from PIL import Image
import numpy as np
import time

def rle_compress(pixel_array):
    compressed_result = []
    current_pixel = pixel_array[0]
    repeat_counter = 1

    for pixel in pixel_array[1:]:
        if pixel == current_pixel:
            repeat_counter += 1
        else:
            compressed_result.append([current_pixel, repeat_counter])
            current_pixel = pixel
            repeat_counter = 1

    compressed_result.append([current_pixel, repeat_counter])
    return compressed_result

image = Image.open("images/photo.png").convert("L")

pixels = np.array(image).flatten()
start_time = time.time()
compressed_data = rle_compress(pixels)

original_size = len(pixels)
compressed_size = len(compressed_data)

end_time = time.time()

print("Время работы алгоритма:", end_time - start_time, "секунд")
print("Исходный размер:", original_size)
print("Размер после сжатия:", compressed_size)