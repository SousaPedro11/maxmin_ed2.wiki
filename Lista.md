# Solução da Lista

1. O que significa dizer que uma função g(n) é **O(f(n))**?

Some Markdown text with <span style="color: red"> some blue text </span>.

Some Markdown text with <span style="color: rgb(0, 0, 0)"> some blue text </span>.

Some Markdown text with <font color="#000000"> some *blue* text </font>.

Some Markdown text with <font color="red"> some *blue* text </font>.

```diff
+ Some Markdown text with <span style="color: red;"> some *blue* text </span>.
- Some Markdown text with <span style="color: red;"> some *blue* text </span>.
```

2. O que significa dizer que um algoritmo executa um tempo de execução proporcional a **n**?  


3. Explique a diferença entre **O(1)** e **O(2)**?

4. Qual os valores de c e n que satisfazem a definição 2n<sup>2</sup>−3n ∈ **O(n<sup>2</sup>)**
idem **Ω(n<sup>2</sup>) c=1/2 e n=7 para **O(n<sup>2</sup>)** e c=1/14 e n=7 para **Ω(n<sup>2</sup>)**

5. Quais os valores de **c1** , **c2** e **n** que satisfazem a definição 2n<sup>2</sup>−3n
∈ **Θ(n<sup>2</sup>)** c1=1/14 , c2=1/2 e n=7

6. Qual algoritmo você prefere: um algoritmo que requer **n<sup>5</sup>** passos ou um que
requer **2<sup>n</sup>** passos? Faça uma análise, considerando que a distinção entre algoritmos
polinomiais eficientes e algoritmos exponenciais ineficientes possuem algumas exceções.

7. Implementar os três algoritmos apresentados em sala maxmin1, maxmin2 e maxmin3 vistos em sala de aula
para obter o máximo e o mínimo de um conjunto contendo n elementos. Execute os mesmos para valores
suficientemente grandes de n. Meça o tempo de execução para cada algoritmo para o melhor, pior e caso
esperado. Comente os resultados obtidos.

8. Implementar o algoritmo guloso visto em sala para resolver o problema da malha rodoviária, sugestão, 
representar a malha por uma matriz nxm.