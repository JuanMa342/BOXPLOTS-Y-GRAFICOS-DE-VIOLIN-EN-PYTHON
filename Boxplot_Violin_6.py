import matplotlib.pyplot as plt
import numpy as np

# Generación de Datos de Ejemplo
np.random.seed(0)
datos=[np.random.normal(0,std,100) for std in range (1,4)]

# Personalización de Ejes y Leyendas
plt.boxplot(datos,patch_artist=True,labels=['A','B','C'],
            boxprops=dict(facecolor='lightgreen',color='green'),
            whiskerprops=dict(color='green'),
            capprops=dict(color='green'),
            medianprops=dict(color='red'))
plt.title('Boxplot con Leyenda y Etiquetas')
plt.xlabel('Grupo')
plt.ylabel('Valores')
plt.grid(True)
plt.show()