import matplotlib.pyplot as plt
import numpy as np

# Generación de Datos de Ejemplo
datos_agrupados = [np.random.normal(loc,scale,100) for loc,scale in zip(range(1,4),range(1,4))]

# Boxplots con Datos Agrupados
plt.boxplot(datos_agrupados,patch_artist=True,labels=['Grupo1','Grupo2','Grupo3'],
            boxprops=dict(facecolor='lightcoral',color='darkred'),
            whiskerprops=dict(color='darkred'),
            capprops=dict(color='darkred'),
            medianprops=dict(color='yellow'))
plt.title('Boxplot con Datos Agrupados')
plt.xlabel('Grupo')
plt.ylabel('Valores')
plt.show()