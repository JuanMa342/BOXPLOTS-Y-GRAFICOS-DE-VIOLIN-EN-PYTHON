import matplotlib.pyplot as plt
import numpy as np

# Generación de Datos de Ejemplo
np.random.seed(0)
datos=[np.random.normal(0,std,100) for std in range (1,4)]

# Creación de un Boxplot Básico
plt.boxplot(datos)
plt.title('Boxplot Básico')
plt.xlabel('Grupo')
plt.ylabel('Valores')
plt.show()