from PIL import Image
import time
import io

image = Image.open("images/photo.png").convert("RGB")

quality_values = [90, 70, 50, 30]

for quality in quality_values:

    start_time = time.time()

    memory_buffer = io.BytesIO()

    image.save(
        memory_buffer,
        format="JPEG",
        quality=quality
    )

    end_time = time.time()

    original_size = len(image.tobytes())

    compressed_size = len(
        memory_buffer.getvalue()
    )

    print("Качество JPEG:", quality)

    print("Исходный размер:",
          original_size*8, "бит")

    print("Размер после сжатия:",
          compressed_size*8, "бит")

    print("Время работы:",
          end_time - start_time, "секунд")

    print("-" * 40)