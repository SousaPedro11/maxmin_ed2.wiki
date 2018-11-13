   Os algoritmos MaxMin são utilizados para verificar uma lista ou vetor (numéricos), identificar e retornar o maior e o menor valor.
   Estes algoritmos, por apresentarem apenas 1 loop, possuem complexidade linear (**O(n)**). A variação do tempo entre os 3 algoritmos MaxMin implementados não é grande, tais variações ocorrem devido o diferente número de instruções de tempo constante **O(1)** presentes em cada um deles.
   
# Implementação em Java
## MaxMin1
```java
public static int[] maxMin1(final List<Integer> lista, final int n) {

	final List<Integer> listaAux = new ArrayList<>(lista);

	// inicializa max e min como o valor do primeiro elemento da lista
	int maximo = listaAux.get(0);
	int minimo = listaAux.get(0);

	// varre o a lista fazendo as comparações
	for (int i = 1; i < n; i++) {
		if (listaAux.get(i) > maximo) {// se o elemento na posicao i da lista for maior que a variavel maximo, esta assume o valor do elemento
			maximo = listaAux.get(i);
		}
		if (listaAux.get(i) < minimo) {// se o elemento na posicao i da lista for menor que a variavel minimo, esta assume o valor do elemento
			minimo = listaAux.get(i);
		}
	}

	// saida
	final int maxMin[] = new int[2];
	maxMin[0] = maximo;
	maxMin[1] = minimo;
	return maxMin;

}
```
## MaxMin2
```java
public static int[] maxMin2(final List<Integer> lista, final int n) {

	final List<Integer> listaAux = new ArrayList<>(lista);

	// inicializa max e min como o valor do primeiro elemento da lista
	int maximo = listaAux.get(0);
	int minimo = listaAux.get(0);

	// varre a lista fazendo as comparações
	for (int i = 1; i < n; i++) {
		if (listaAux.get(i) > maximo) {// se o elemento na posicao i da lista for maior que a variavel maximo, esta assume o valor do elemento
			maximo = listaAux.get(i);
		} else if (listaAux.get(i) < minimo) {// senao, se o elemento na posicao i da lista for menor que a variavel minimo, esta assume o valor do elemento
			minimo = listaAux.get(i);
		}
	}

	// saida
	final int maxMin[] = new int[2];
	maxMin[0] = maximo;
	maxMin[1] = minimo;
	return maxMin;

}
```

## MaxMin3

```java
public static int[] maxMin3(final List<Integer> lista, final int n) {

	final List<Integer> listaAux = new ArrayList<>(lista);

	// inicializa maximo e minimo como o valor do primeiro elemento da lista
	int maximo;
	int minimo;
	int fimDoAnel;

	if ((n % 2) > 0) {// se n for par
		listaAux.add(listaAux.get(n - 1));
		fimDoAnel = n;
	} else {// se nao for par
		fimDoAnel = n - 1;
	}

	if (listaAux.get(0) > listaAux.get(1)) {// se o primeiro elemento for maior que o segundo
		maximo = listaAux.get(0);
		minimo = listaAux.get(1);
	} else {// se o primeiro elemento não for maior que o segundo
		maximo = listaAux.get(1);
		minimo = listaAux.get(0);
	}

	int i = 2;
	// varre a lista fazendo as comparações
	while (i < fimDoAnel) {
		if (listaAux.get(i) > listaAux.get(i + 1)) {// se o elemento da lista for maior que o proximo elemento
			if (listaAux.get(i) > maximo) {// se este elemento for o maior
				maximo = listaAux.get(i);
			}

			if (listaAux.get(i + 1) < minimo) {
				minimo = listaAux.get(i + 1);
			}
		} else {
			if (listaAux.get(i) < minimo) {
				minimo = listaAux.get(i);
			}

			if (listaAux.get(i + 1) > maximo) {
				maximo = listaAux.get(i + 1);
			}
		}
		i += 2;
	}

	// saida
	final int maxMin[] = new int[2];
	maxMin[0] = maximo;
	maxMin[1] = minimo;
	return maxMin;

}
```
# Implementação em Python
```python
'''
Universidade Federal do Para
Instituto de Ciencias Eaxatas e Naturais
Faculdade de Computacao - Bacharelado em Sistemas de Informacao
Disciplina: Estruturas de Dados II
Prof.: Lidio Mauro Lima de Campos
Estudante: Pedro Paulo Lisboa de Sousa      Matricula: 201711140038
'''

from random import *
import time

def result(maximo,minimo):
	return "Maximo = %s, Minimo = %s\n" % (maximo, minimo)

def maxmin1(v):
	start = time.time()
	maximo = v[0]
	minimo = v[0]
	for i in range(1,len(v)):
		if v[i] > maximo:
			maximo = v[i]
		if v[i] < minimo:
			minimo = v[i]
	return "MaxMin1\n" + result(maximo,minimo) + ("Tempo de execucao: %s segundos\n" % (time.time() - start))

def maxmin2(v):
	start = time.time()
	maximo = v[0]
	minimo = v[0]
	for i in range(1,len(v)):
		if v[i] > maximo:
			maximo = v[i]
		elif v[i] < minimo:
			minimo = v[i]
	return "MaxMin2\n" + result(maximo,minimo) + ("Tempo de execucao: %s segundos\n" % (time.time() - start))

def maxmin3(v):
	start = time.time()
	n = len(v)
	if (n % 2) > 0:
		v.append(v[n-1])
		fimDoAnel = n
	else:
		fimDoAnel = n - 1
	if v[0] > v[1]:
		maximo = v[0]
		minimo = v[1]
	else:
		maximo = v[1]
		minimo = v[0]
	i = 2
	while i < fimDoAnel:
		if v[i] > v[i+1]:
			if v[i] > maximo:
				maximo = v[i]
			if v[i+1] < minimo:
				minimo = v[i+1]
		else:
			if v[i] < minimo:
				minimo = v[i]
			if v[i+1] > maximo:
				maximo = v[i+1]
		i += 2
	return "MaxMin3\n" + result(maximo,minimo) + ("Tempo de execucao: %s segundos\n" % (time.time() - start))

vetor = []
tamanho = 50000
for x in range(0,tamanho):
	num = randint(0,99999)
	vetor.append(num)

medio = vetor
melhor = sorted(medio)
pior = sorted(medio, reverse=True)

#Melhor caso
print("Melhor caso")
print(maxmin1(melhor))
print(maxmin2(melhor))
print(maxmin3(melhor))

#Medio caso
print("Caso Medio")
print(maxmin1(medio))
print(maxmin2(medio))
print(maxmin3(medio))

#Pior caso
print("Pior caso")
print(maxmin1(pior))
print(maxmin2(pior))
print(maxmin3(pior))
```

# Complexidade
   Para analizar a complexidade e seus tempos de execução, devemos utilizar o melhor, pior e o caso médio. Em geral medimos pelo pior caso, ja que se o algoritmo se comporta bem no pior caso se comportará bem no melhor caso.
   
   No entanto aqui mostraremos as complexidades para todos os casos, conforme a tabela abaixo:
   
|         |  melhor  |   pior  |    médio    |
|:-------:|:--------:|:--------:|:----------:|
| MaxMin1 |  2(n-1)  |  2(n-1)  |   2(n-1)   |
| MaxMin2 |    n-1   |  2(n-1)  | 3n/2 - 3/2 |
| MaxMin3 | 3n/2 - 2 | 3n/2 - 2 |  3n/2 - 2  |
   
   Podemos analisar graficamente a complexidade dos algoritmos de acordo com o aumento do número de entradas. Quanto menor o crescimento, melhor.
   
   + Cor referente aos algoritmos:
		+ <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/8/82/Blue_Square.svg/780px-Blue_Square.svg.png" width="20"> - MaxMin1  
		+ <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/2/24/Solid_purple.svg/512px-Solid_purple.svg.png" width="20"> - MaxMin2  
		+ <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/b/b2/Green_square.svg/512px-Green_square.svg.png" width="20"> - MaxMin3

## Melhor Caso
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/melhor.png" width="640">
   
## Caso Médio
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/medio.png" width="640">
   
## Pior Caso
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/pior.png" width="640">
   
# Teste
## MaxMinTotal
   Este teste foi gerado utilizando o suite .xml do projeto, no qual os algoritmos são testados 3 vezes para o mesmo vetor. Na imagem abaixo temos a soma dos 3 tempos de execução somados para cada um dos testes.
   
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/MaxMinTesteTotal2.PNG" width="640">