import cv2
import numpy as np
import matplotlib.pyplot as plt

# Завантаження картинки
image = cv2.imread("images/test.jpg")

# Переведення BGR -> RGB
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Розмір блоку
block_size = 32

# Розміри картинки
h, w, _ = image.shape

# Обрізання під розмір блоку
h = (h // block_size) * block_size
w = (w // block_size) * block_size

image = image[:h, :w]

# Масив для блоків
blocks = []

# Розбиття зображення на блоки
for y in range(0, h - block_size + 1, block_size):
    for x in range(0, w - block_size + 1, block_size):

        block = image[y:y + block_size, x:x + block_size]
        blocks.append(block)

# Кількість блоків
num_blocks = len(blocks)

# Створення ключа перестановки
indices = np.arange(num_blocks)

# Перемішування
np.random.shuffle(indices)

# Шифрування
shuffled_blocks = [blocks[i] for i in indices]

# Створення зашифрованого зображення
encrypted = image.copy()

i = 0

for y in range(0, h - block_size + 1, block_size):
    for x in range(0, w - block_size + 1, block_size):

        encrypted[y:y + block_size, x:x + block_size] = shuffled_blocks[i]

        i += 1

# -----------------------------
# ДЕШИФРУВАННЯ
# -----------------------------

# Порожній масив для відновлення
decrypted_blocks = [None] * num_blocks

# Повернення блоків на місце
for i, idx in enumerate(indices):
    decrypted_blocks[idx] = shuffled_blocks[i]

# Відновлене зображення
decrypted = image.copy()

i = 0

for y in range(0, h - block_size + 1, block_size):
    for x in range(0, w - block_size + 1, block_size):

        decrypted[y:y + block_size, x:x + block_size] = decrypted_blocks[i]

        i += 1

# -----------------------------
# ВІДОБРАЖЕННЯ
# -----------------------------

plt.figure(figsize=(15,5))

# Оригінал
plt.subplot(1,3,1)
plt.imshow(image)
plt.title("Оригінал")
plt.axis("off")

# Зашифроване
plt.subplot(1,3,2)
plt.imshow(encrypted)
plt.title("Зашифроване")
plt.axis("off")

# Дешифроване
plt.subplot(1,3,3)
plt.imshow(decrypted)
plt.title("Дешифроване")
plt.axis("off")

cv2.imwrite("images/encrypted.png", cv2.cvtColor(encrypted, cv2.COLOR_RGB2BGR))
cv2.imwrite("images/decrypted.png", cv2.cvtColor(decrypted, cv2.COLOR_RGB2BGR))

plt.show()