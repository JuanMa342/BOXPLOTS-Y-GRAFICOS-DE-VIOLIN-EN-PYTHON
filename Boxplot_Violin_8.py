import matplotlib.pyplot as plt
import numpy as np

# Generación de Datos de Ejemplo
datos_agrupados = [np.random.normal(loc,scale,100) for loc,scale in zip(range(1,4),range(1,4))]

# Gráficos de Violín con Datos Agrupados
plt.violinplot(datos_agrupados,showmeans=True)
plt.title('Gráfico de Violín con Datos Agrupados')
plt.xlabel('Grupo')
plt.ylabel('Valores')
plt.show()