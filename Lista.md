# Solução da Lista

1. O que significa dizer que uma função g(n) é **O(f(n))**?

   Significa que **f(n)** domina assintóticamente **g(n)**. Onde:  
   g(n) <= c.f(n) para todo n>=m com c e m positivos.

2. O que significa dizer que um algoritmo executa um tempo de execução proporcional a **n**?

   O algoritmo tem complexidade linear, na qual o tempo de execução é proporcioal a **n**. Se **n** dobra o tempo dobra.

3. Explique a diferença entre **O(1)** e **O(2)**?

   De acordo com a notação **Big O**, **O(1)** é uma complexidadede de tempo constante que executa um número fixo de operações independente da entrada.  
   A soma das complexidades das instruções de tempo constante do algoritmo é **c.O(1)**, onde **c** é o número de operações.
   Segundo isso, **O(2)** não poderia significar 2 instruções de tempo constante.  
   Logo, podemos inferir que: **O(2)** corresponde a uma complexidade linear (**O(n)**) com **n=2**.

4. Qual os valores de c e n que satisfazem a definição 2n<sup>2</sup>−3n ∈ **O(n<sup>2</sup>)**
idem **Ω(n<sup>2</sup>)**

   c=1/2 e n=7 para **O(n<sup>2</sup>)** e c=1/14 e n=7 para **Ω(n<sup>2</sup>)**

5. Quais os valores de **c1** , **c2** e **n** que satisfazem a definição 2n<sup>2</sup>−3n
∈ **Θ(n<sup>2</sup>)**
   
   c1=1/14 , c2=1/2 e n=7

6. Qual algoritmo você prefere: um algoritmo que requer **n<sup>5</sup>** passos ou um que
requer **2<sup>n</sup>** passos? Faça uma análise, considerando que a distinção entre algoritmos
polinomiais eficientes e algoritmos exponenciais ineficientes possuem algumas exceções.

   Depende do valor de **n**, para **2<=n<=22** temos: **n<sup>5</sup>>2<sup>n</sup>**. Logo nesse intervalo **2<sup>n</sup>** é melhor, mas fora desse intervalo **n<sup>5</sup>** é melhor.  
   Podemos visualizar isso no gráfico abaixo:
   
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/q5.gif" width="640">
   
   Podemos conferir os resultados na tabela abaixo:
   
   |  n |  n^{5}  |  2^{n}  |
   |:--:|:-------:|:-------:|
   |  1 |    1    |    2    |
   |  2 |    32   |    4    |
   |  3 |   243   |    8    |
   |  4 |   1024  |    16   |
   |  5 |   3125  |    32   |
   |  6 |   7776  |    64   |
   |  7 |  16807  |   128   |
   |  8 |  32768  |   256   |
   |  9 |  59049  |   512   |
   | 10 |  100000 |   1024  |
   | 11 |  161051 |   2048  |
   | 12 |  248832 |   4096  |
   | 13 |  371293 |   8192  |
   | 14 |  537824 |  16384  |
   | 15 |  759375 |  32768  |
   | 16 | 1048576 |  65536  |
   | 17 | 1419857 |  131072 |
   | 18 | 1889568 |  262144 |
   | 19 | 2476099 |  524288 |
   | 20 | 3200000 | 1048576 |
   | 21 | 4084101 | 2097152 |
   | 22 | 5153632 | 4194304 |
   | 23 | 6436343 | 8388608 |

7. Implementar os três algoritmos apresentados em sala maxmin1, maxmin2 e maxmin3 vistos em sala de aula
para obter o máximo e o mínimo de um conjunto contendo n elementos. Execute os mesmos para valores
suficientemente grandes de n. Meça o tempo de execução para cada algoritmo para o melhor, pior e caso
esperado. Comente os resultados obtidos.

   [Classes referentes ao problema MaxMin](https://github.com/SousaPedro11/maxmin_ed2/tree/master/src/maxmin_ed2)
   
8. Implementar o algoritmo guloso visto em sala para resolver o problema da malha rodoviária, sugestão, 
representar a malha por uma matriz nxm.

   [Classes referentes ao TSP](https://github.com/SousaPedro11/maxmin_ed2/tree/master/src/guloso/tsp)