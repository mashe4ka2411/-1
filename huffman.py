from PIL import Image
import numpy as np
import time
from collections import Counter
import heapq

def build_huffman_codes(pixel_data):

    pixel_frequency = Counter(pixel_data)
    priority_queue = []

    for pixel_value, freq in pixel_frequency.items():
        priority_queue.append([freq, [pixel_value, ""]])

    heapq.heapify(priority_queue)

    while len(priority_queue) > 1:

        left_node = heapq.heappop(priority_queue)
        right_node = heapq.heappop(priority_queue)

        for pair in left_node[1:]:
            pair[1] = '0' + pair[1]

        for pair in right_node[1:]:
            pair[1] = '1' + pair[1]

        merged_node = [
            left_node[0] + right_node[0]
        ] + left_node[1:] + right_node[1:]

        heapq.heappush(priority_queue, merged_node)

    huffman_table = sorted(
        heapq.heappop(priority_queue)[1:],
        key=lambda item: len(item[1])
    )

    return dict(huffman_table), pixel_frequency

image = Image.open("images/photo.png").convert("L")

pixels = np.array(image).flatten()

start_time = time.time()

codes, frequencies = build_huffman_codes(pixels)

compressed_bits = 0

for pixel_value in frequencies:

    compressed_bits += (
        frequencies[pixel_value] *
        len(codes[pixel_value])
    )

end_time = time.time()

original_bits = len(pixels) * 8

print("Исходный размер:", original_bits, "бит")
print("Размер после сжатия:", compressed_bits, "бит")
print("Время работы:", end_time - start_time, "секунд")
