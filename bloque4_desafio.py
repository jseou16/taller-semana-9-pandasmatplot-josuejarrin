
import pandas as pd

datos = {
'reactor': ['R1','R1','R1','R2','R2','R2','R3','R3'],
'turno': ['manana','tarde','noche','manana','tarde','noche','manana','tarde'],
'temperatura': [85, 92, 78, 95, 88, 91, 76, 83],
'eficiencia': [91.2, 87.5, 94.1, 83.3, 89.7, 85.0, 96.4, 92.8],
'incidentes': [0, 1, 0, 2, 0, 1, 0, 0]
}

df = pd.DataFrame(datos)

import matplotlib.pyplot as plt 

df['estado'] = df['temperatura'].apply(lambda t: 'critico' if t > 90 else 'normal')

print(df['estado'].value_counts())

promedioDeEficiencia = df.groupby('reactor')['eficiencia'].mean()

plt.figure(figsize=(7,4))

plt.bar(promedioDeEficiencia.index, promedioDeEficiencia.values, color=['green', 'blue', 'orange'])

plt.xlabel('Reactor')
plt.ylabel('Eficiencia Promedio')
plt.title('Eficiencia promedio por reactor')

plt.show()