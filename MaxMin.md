   Os algoritmos MaxMin são utilizados para verificar uma lista ou vetor (numéricos), identificar e retornar o maior e o menor valor.
   Estes algoritmos, por apresentarem apenas 1 loop, possuem complexidade linear (**O(n)**). A variação do tempo entre os 3 algoritmos MaxMin implementados não é grande, tais variações ocorrem devido o diferente número de instruções de tempo constante **O(1)** presentes em cada um deles.
   
## MaxMin1
```java
public static int[] maxMin1(final List<Integer> vetor, final int n) {

        final List<Integer> vetorAux = new ArrayList<>(vetor);

        // inicializa max e min como o valor do primeiro elemento do vetor
        int maximo = vetorAux.get(0);
        int minimo = vetorAux.get(0);

        // varre o vetor fazendo as comparações
        for (int i = 1; i < n; i++) {
            if (vetorAux.get(i) > maximo) {// se o elemento na posicao i do vetor for maior que a variavel maximo, esta assume o valor do elemento
                maximo = vetorAux.get(i);
            }
            if (vetorAux.get(i) < minimo) {// se o elemento na posicao i do vetor for menor que a variavel minimo, esta assume o valor do elemento
                minimo = vetorAux.get(i);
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
public static int[] maxMin2(final List<Integer> vetor, final int n) {

        final List<Integer> vetorAux = new ArrayList<>(vetor);

        // inicializa max e min como o valor do primeiro elemento do vetor
        int maximo = vetorAux.get(0);
        int minimo = vetorAux.get(0);

        // varre o vetor fazendo as comparações
        for (int i = 1; i < n; i++) {
            if (vetorAux.get(i) > maximo) {// se o elemento na posicao i do vetor for maior que a variavel maximo, esta assume o valor do elemento
                maximo = vetorAux.get(i);
            } else if (vetorAux.get(i) < minimo) {// senao, se o elemento na posicao i do vetor for menor que a variavel minimo, esta assume o valor
                                                  // do
                // elemento
                minimo = vetorAux.get(i);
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
public static int[] maxMin3(final List<Integer> vetor, final int n) {

        final List<Integer> vetorAux = new ArrayList<>(vetor);

        // inicializa maximo e minimo como o valor do primeiro elemento do vetor
        int maximo;
        int minimo;
        int fimDoAnel;

        if ((n % 2) > 0) {// se n for par
            vetorAux.add(vetorAux.get(n - 1));
            fimDoAnel = n;
        } else {// se nao for par
            fimDoAnel = n - 1;
        }

        if (vetorAux.get(0) > vetorAux.get(1)) {// se o primeiro elemento for maior que o segundo
            maximo = vetorAux.get(0);
            minimo = vetorAux.get(1);
        } else {// se o primeiro elemento não for maior que o segundo
            maximo = vetorAux.get(1);
            minimo = vetorAux.get(0);
        }

        int i = 2;
        // varre o vetor fazendo as comparações
        while (i < fimDoAnel) {
            if (vetorAux.get(i) > vetorAux.get(i + 1)) {// se o elemento do vetor for maior que o proximo elemento
                if (vetorAux.get(i) > maximo) {// se este elemento for o maior
                    maximo = vetorAux.get(i);
                }

                if (vetorAux.get(i + 1) < minimo) {
                    minimo = vetorAux.get(i + 1);
                }
            } else {
                if (vetorAux.get(i) < minimo) {
                    minimo = vetorAux.get(i);
                }

                if (vetorAux.get(i + 1) > maximo) {
                    maximo = vetorAux.get(i + 1);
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
## Complexidade
   Para analizar a complexidade e seus tempos de execução, devemos utilizar o melhor, pior e o caso médio. Em geral medimos pelo pior caso, ja que se o algoritmo se comporta bem no pior caso se comportará bem no melhor caso.
   
   No entanto aqui mostraremos as complexidades para todos os casos, conforme a tabela abaixo:
   
|         |  melhor  |   pior  |    médio    |
|:-------:|:--------:|:--------:|:----------:|
| MaxMin1 |  2(n-1)  |  2(n-1)  |   2(n-1)   |
| MaxMin2 |    n-1   |  2(n-1)  | 3n/2 - 3/2 |
| MaxMin3 | 3n/2 - 2 | 3n/2 - 2 |  3n/2 - 2  |
   
   Podemos analisar graficamente a complexidade dos algoritmos de caordo com o aumento do número de entradas.
   
   + Cor referente aos algoritmos:
		+ <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/8/82/Blue_Square.svg/780px-Blue_Square.svg.png" width="20"> - MaxMin1  
		+ <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/2/24/Solid_purple.svg/512px-Solid_purple.svg.png" width="20"> - MaxMin2  
		+ <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/b/b2/Green_square.svg/512px-Green_square.svg.png" width="20"> - MaxMin3

### Melhor Caso
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/melhor.png" width="640">
   
### Caso Médio
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/medio.png" width="640">
   
### Pior Caso
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/pior.png" width="640">
   
# Teste
## MaxMinTotal
   Este teste foi gerado utilizando o suite .xml do projeto, no qual os algoritmos são testados 3 vezes para o mesmo vetor. Na imagem abaixo temos a soma dos 3 tempos de execução somados para cada um dos testes.
   
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/MaxMinTesteTotal.PNG" width="640">