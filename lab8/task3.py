# За допомогою діаграми типу scatter, побудувати коло, горизонтальну, а
# потім вертикальну «вісімки» з маркерів. Підказка: Для формування
# списків координат маркерів для побудови «вісімок» рекомендовано
# застосувати функції синуса та косинуса частоти яких відрізняються в 2
# рази.

import matplotlib.pyplot as plt
import math

t = [i * 2*math.pi / 100 for i in range(101)]

x1 = [math.cos(i) for i in t]
y1 = [math.sin(i) for i in t]

x2 = [math.sin(i) for i in t]
y2 = [math.sin(2*i)/2 for i in t]

x3 = [math.sin(2*i)/2 for i in t]
y3 = [math.sin(i) for i in t]

fig, ax = plt.subplots(1, 3, figsize=(15, 5))

#Circle
ax[0].scatter(x1, y1, color='blue', marker='o', s=20)
ax[0].set_title('Circle')
ax[0].grid(True)
ax[0].axis('equal')

#Horizontal Eight
ax[1].scatter(x2, y2, color='red', marker='s', s=20)
ax[1].set_title('Horizontal Eight')
ax[1].grid(True)
ax[1].axis('equal')

#Vertical Eight
ax[2].scatter(x3, y3, color='green', marker='^', s=20)
ax[2].set_title('Vertical Eight')
ax[2].grid(True)
ax[2].axis('equal')

plt.tight_layout()
plt.show()

