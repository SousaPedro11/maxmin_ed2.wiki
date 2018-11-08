# Algoritmo
   Os algoritmos MaxMin são utilizados para verificar uma lista ou vetor (numéricos), identificar e retornar o maior e o menor valor.
   Estes algoritmos, por apresentarem apenas 1 loop, possuem complexidade linear (de ordem **n**). A variação do tempo entre os 3 algoritmos MaxMin implementados não é grande.
   
## MaxMin1
'''java

public static int[] maxMin1(final Integer[] vetor, final int n) {

   // inicializa max e min como o valor do primeiro elemento do vetor
   int maximo = vetor[0];
   int minimo = vetor[0];

   // varre o vetor fazendo as comparações
      for (int i = 1; i < n; i++) {
         if (vetor[i] > maximo) {// se o elemento na posicao i do vetor for maior que a variavel maximo, esta assume o valor do elemento
             maximo = vetor[i];
         }
         if (vetor[i] < minimo) {// se o elemento na posicao i do vetor for menor que a variavel minimo, esta assume o valor do elemento
             minimo = vetor[i];
         }
      }

   // saida
      final int maxMin[] = new int[2];
         maxMin[0] = maximo;
         maxMin[1] = minimo;
         return maxMin;
      }
'''

```ruby
require 'redcarpet'
markdown = Redcarpet.new("Hello World!")
puts markdown.to_html
```
## MaxMin2

## MaxMin3

## Complexidade
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/melhor.png" width="640">
   
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/medio.png" width="640">
   
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/pior.png" width="640">
   
# Teste
## MaxMinTotal
   <img src="https://raw.githubusercontent.com/wiki/SousaPedro11/maxmin_ed2/images/MaxMinTesteTotal.PNG" width="640">