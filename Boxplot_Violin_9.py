import matplotlib.pyplot as plt
import numpy as np

# Generación de Datos de Ejemplo
np.random.seed(0)
datos=[np.random.normal(0,std,100) for std in range (1,4)]

# Subplots con Boxplots y Gráficos de Violín
fig,axs = plt.subplots(2,1,figsize=(8,12))
axs[0].boxplot(datos,patch_artist=True,labels=['A','B','C'],
               boxprops=dict(facecolor='lightblue',color='blue'),
               whiskerprops=dict(color='blue'),
               capprops=dict(color='blue'),
               medianprops=dict(color='red'))
axs[0].set_title('Boxplot')
axs[1].violinplot(datos,showmeans=True)
axs[1].set_title('Gráfico de Violín')
plt.tight_layout()
plt.show()