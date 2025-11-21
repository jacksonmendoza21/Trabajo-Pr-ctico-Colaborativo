import matplotlib.pyplot as plt
import numpy as np

# 1. Crear arrays
a = np.array([1, 2, 3, 4])  # Matriz Unidimecional
aa = np.array([[1, 2], [3, 4]])  # Matriz Bidimensional
b = np.zeros((2, 3))        # Matriz de ceros 2x3
c = np.ones((3, 2))         # Matriz de unos 3x2
d = np.arange(0, 10, 2)     # [0,2,4,6,8]
e = np.linspace(0, 1, 5)    # 5 valores igualmente espaciados entre 0 y 1


# 2. Revisar arrays
print("Tamaño dela Matriz a:", a.shape)
print("Size de b:", b.size)
print("Tipo de datos de c:", c.dtype)
print("Número de dimensiones de aa:", aa.ndim)

# 3. Transformar arrays
h = a.reshape((2, 2))
print("Array a reshaped:\n", h)
print("Array a flatten:", h.flatten())

# 4. Operaciones matemáticas
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])
print("Suma:", np.add(x, y))
print("Resta:", np.subtract(x, y))
print("Multiplicación:", np.multiply(x, y))
print("División:", np.divide(y, x))
print("Producto punto:", np.dot(x, y))

# 5. Funciones estadísticas
print("Media de x:", np.mean(x))
print("Mediana de x:", np.median(x))
print("Desviación estándar de y:", np.std(y))
print("Suma de y:", np.sum(y))
print("Máximo de y:", np.max(y))
print("Índice del mínimo de y:", np.argmin(y))

# 6. Funciones lógicas y de comparación
print("Valores mayores que 2 en x:", x > 2)
print("Dónde x > 2:", np.where(x > 2))
print("Todos mayores que 0?", np.all(x > 0))
print("Alguno mayor que 2?", np.any(x > 2))

# 7. Otras funciones útiles
print("Transpuesta de h:\n", np.transpose(h))
print("Transpuesta usando .T:\n", h.T)
print("Concatenar x y [7,8,9]:", np.concatenate([x, [7, 8, 9]]))
print("Valores únicos de [1,2,2,3,3,3]:", np.unique([1, 2, 2, 3, 3, 3]))


# Proyecto #1

fig = plt.figure()
ax = fig.add_subplot(projection='3d')

X = np.arange(-5, 5, 0.15)
Y = np.arange(-5, 5, 0.15)
X, Y = np.meshgrid(X, Y)
R = np.sqrt(X**2 + Y**2)
Z = np.sin(R)

ax.plot_surface(X, Y, Z, rstride=1, cstride=1, cmap='viridis')

plt.show()


# Proyecto #2

# Tu matriz original en escala de grises
matriz = np.array([
    [0, 10, 20, 30, 40, 50, 60, 70, 80, 90],
    [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
    [20, 30, 40, 50, 60, 70, 80, 90, 100, 110],
    [30, 40, 50, 60, 70, 80, 90, 100, 110, 120],
    [40, 50, 60, 70, 80, 90, 100, 110, 120, 130],
    [50, 60, 70, 80, 90, 100, 110, 120, 130, 140],
    [60, 70, 80, 90, 100, 110, 120, 130, 140, 150],
    [70, 80, 90, 100, 110, 120, 130, 140, 150, 160],
    [80, 90, 100, 110, 120, 130, 140, 150, 160, 170],
    [90, 100, 110, 120, 130, 140, 150, 160, 170, 180]
])

# Color RGB definido por ti
color_base = np.array([10, 255, 50])

# Normalizamos la matriz a valores entre 0 y 1
matriz_norm = matriz / matriz.max()

# Convertimos la imagen a RGB multiplicando cada pixel por el color base
imagen_rgb = matriz_norm[..., None] * color_base

# Mostramos la imagen
plt.imshow(imagen_rgb.astype(np.uint8))

# Añadimos títulos y etiquetas a los ejes
plt.title("Imagen en color RGB usando color_base")
plt.xlabel("Columnas")
plt.ylabel("Filas")

# Mostramos la barra de color para referencia
plt.colorbar(label="Intensidad normalizada")

plt.show()
