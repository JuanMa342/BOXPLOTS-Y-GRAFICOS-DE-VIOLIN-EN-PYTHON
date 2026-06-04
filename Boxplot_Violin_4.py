import matplotlib.pyplot as plt
import numpy as np

# Generación de Datos de Ejemplo
np.random.seed(0)
datos=[np.random.normal(0,std,100) for std in range (1,4)]
datos2 = np.random.randn(1000)+2

# Gráficos de Violín Múltiples para comparar Distribuciones
fig,axs = plt.subplots(1,2,figsize=(12,6))
axs[0].violinplot(datos)
axs[0].set_title('Gráficos de Violín Grupo 1')
axs[0].set_xlabel('Grupo')
axs[0].set_ylabel('Valores')
axs[1].violinplot(datos2)
axs[1].set_title('Gráficos de Violín Grupo 2')
axs[1].set_xlabel('Grupo')
axs[1].set_ylabel('Valores')
plt.tight_layout()
plt.show()