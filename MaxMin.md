   Os algoritmos MaxMin são utilizados para verificar uma lista ou vetor (numéricos), identificar e retornar o maior e o menor valor.
   Estes algoritmos, por apresentarem apenas 1 loop, possuem complexidade linear (**O(n)**). A variação do tempo entre os 3 algoritmos MaxMin implementados não é grande, tais variações ocorrem devido o diferente número de instruções de tempo constante **O(1)** presentes em cada um deles.
   
# 1. Implementação em Java
### 1.1. MaxMin1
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
## 1.2. MaxMin2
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

### 1.3. MaxMin3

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
# 2. Implementação em Python

# 3. Complexidade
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

## 3.1. Melhor Caso
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/melhor.png" width="640">
   
## 3.2. Caso Médio
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/medio.png" width="640">
   
## 3.3. Pior Caso
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/pior.png" width="640">
   
# 4. Teste
## 4.1. MaxMinTotal
   Este teste foi gerado utilizando o suite .xml do projeto, no qual os algoritmos são testados 3 vezes para o mesmo vetor. Na imagem abaixo temos a soma dos 3 tempos de execução somados para cada um dos testes.
   
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/MaxMinTesteTotal2.PNG" width="640">