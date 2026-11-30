# Побудувати графік одного періоду синуса та косинуса в таких варіантах: 
# а) обидві криві на одному графіку; 
# b) обидві гриві на одному рисунку, але на різних графіках розміщених поруч (горизонтально); 
# c) кожна крива на окремому рисунку. 
# При побудові графіків спробувати різні конфігурації типів маркерів та ліній, а також їх кольорів.

import matplotlib.pyplot as plt
import math

x = [i * 2*math.pi / 100 for i in range(101)]
y_sin = [math.sin(i) for i in x]
y_cos = [math.cos(i) for i in x]

#Var a
plt.figure(figsize=(10, 5))
plt.plot(x, y_sin, label='sin(x)', color = 'blue', linestyle='-', marker='o', markevery=10)
plt.plot(x, y_cos, label='cos(x)', color = 'orange', linestyle='--', marker='x', markevery=10)
plt.title('Sine and Cosine Functions')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.show()
plt.grid(True)

#Var b
fig, ax = plt.subplots(1, 2, figsize=(12, 5))

ax[0].plot(x, y_sin, label='sin(x)', color = 'blue', linestyle='-', marker='o', markevery=10)
ax[0].set_title('Sine Function')
ax[0].set_xlabel('x')
ax[0].set_ylabel('y')
ax[0].legend()
ax[0].grid(True)

ax[1].plot(x, y_cos, label='cos(x)', color = 'orange', linestyle='--', marker='x', markevery=10)
ax[1].set_title('Cosine Function')
ax[1].set_xlabel('x')
ax[1].set_ylabel('y')
ax[1].legend()
ax[1].grid(True)

plt.show()
plt.tight_layout()


#Var c
plt.figure(figsize=(7, 4))
plt.plot(x, y_sin, color='blue', linestyle='--', marker='*', markevery=10)
plt.title('Sine Function')
plt.xlabel('x')
plt.ylabel('sin(x)')
plt.grid(True)
plt.show()

plt.figure(figsize=(7, 4))
plt.plot(x, y_cos, color='orange', linestyle='-.',
         marker='x', markevery=10)
plt.title('Cosine Function')
plt.xlabel('x')
plt.ylabel('cos(x)')
plt.grid(True)
plt.show()