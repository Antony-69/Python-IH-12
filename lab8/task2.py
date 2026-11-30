# Згенерувати (в циклі) список зі 10000 випадкових цілих чисел в
# діапазоні від 10 до 20 включно. Побудувати їх гістограму розподілу

import matplotlib.pyplot as plt
import random

nums = []
for i in range (10000):
    nums.append(random.randint(10, 20))
    
plt.hist(nums, bins = range(10, 21), color = 'blue', edgecolor = 'black')

plt.title('Random numbers histogram')
plt.xlabel('Random numbers')
plt.ylabel('Frequency')
plt.xticks(range(10, 21))
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.show()