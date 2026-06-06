import matplotlib.pyplot as plt
import numpy as np

# Generación de Datos de Ejemplo
np.random.seed(0)
datos=[np.random.normal(0,std,100) for std in range (1,4)]

# Ejemplo Avanzado con Personalización
plt.violinplot(datos,showmeans=True,showmedians=True)
plt.title('Ejemplo Avanzado de Gráfico de Violín')
plt.xlabel('Grupo')
plt.ylabel('Valores')
plt.grid(True)
plt.show()