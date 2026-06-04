import matplotlib.pyplot as plt
import numpy as np

# Generación de Datos de Ejemplo
np.random.seed(0)
datos=[np.random.normal(0,std,100) for std in range (1,4)]

# Creación de Boxplots Múltiples para generar comparaciones de Distribuciones
datos2 = [np.random.normal(1,std,100) for std in range(1,4)]
fig,axs = plt.subplots(1,2,figsize=(12,6))
axs[0].boxplot(datos)
axs[0].set_title('Boxplots Grupo 1')
axs[0].set_xlabel('Grupo')
axs[0].set_ylabel('Valores')
axs[1].boxplot(datos2)
axs[1].set_title('Boxplots Grupo 2')
axs[1].set_xlabel('Grupo')
axs[1].set_ylabel('Valores')
plt.tight_layout()
plt.show()