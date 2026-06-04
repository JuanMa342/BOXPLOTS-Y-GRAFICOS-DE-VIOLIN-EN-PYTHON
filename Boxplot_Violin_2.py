import matplotlib.pyplot as plt
import numpy as np

# Generación de Datos de Ejemplo
np.random.seed(0)
datos=[np.random.normal(0,std,100) for std in range (1,4)]

# Creación de un Gráfico de Violín Básico
plt.violinplot(datos)
plt.title('Gráfico de Violín Básico')
plt.xlabel('Grupo')
plt.ylabel('Valores')
plt.show()