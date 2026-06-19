import matplotlib

matplotlib.use("TkAgg")

import matplotlib.pyplot as plt

categories = ["A", "B", "C", "D"]
valeurs = [15, 25, 10, 20]
colors = ['red', 'pink', 'green', "blue"]

plt.bar(categories, valeurs, color= colors)

plt.title("Diagramme en barres")
plt.xlabel("Catégories")
plt.ylabel("Valeurs")

plt.show()