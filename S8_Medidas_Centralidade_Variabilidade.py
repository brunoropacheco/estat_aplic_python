# Nome: S4_Medidas_Centralidade_Variabilidade.py
# Função: Cálculo das Medidas de centralidade e variabilidade
# Data: 10/10/2025

# Importação das bibliotecas: scipy para gerar estatísticas mais detalhadas\n",
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# parâmetros das amostras com distribuição normal
mu1 = 0      # média
mu2 = 2
sigma1 = 1   # desvio padrão
sigma2 = 2   # desvio padrão
n = 10000    # número de amostras

# gerar amostras da normal
Samples1 = np.random.normal(mu1, sigma1, n)
Samples2 = np.random.normal(mu2, sigma2, n)

N= np.arange(1, n+1)

# mostrar amostra

plt.subplot(211)
plt.ylim(-10,10)
plt.plot(N,Samples1)
plt.ylabel('Amostra 1')
plt.grid()

plt.subplot(212)
plt.ylim(-10,10)
plt.plot(N,Samples2)
plt.ylabel('Amostra 2')
plt.xlabel('n')

plt.grid()
plt.show()

# ALUNOS
# Comparar os gráficos em centralidade e variabilidade

# Médias
m1= np.mean(Samples1)
m2= np.mean(Samples2)

# Desvio pedrão
s1= np.std(Samples1)
s2= np.std(Samples2)

# ALUNOS
# Avaliar as medidas de centralidade e variabilidade com os gráficos








