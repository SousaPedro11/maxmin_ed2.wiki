**Algortimo guloso** é uma técnica de algoritmos para resolver problemas de otimização, ela escolhe a cada iteração, o objeto mais "apetitoso" que vê pela frente. E este objeto passa a fazer parte da solução que o algoritmo constrói.

Ele toma decisões com base na iteração corrente, sem olhar as consequências futuras. Sua característica é jamais voltar atrás em suas decisões, cada escolha é definitiva.
Ele escolhe uma decisão ótima local esperando que leve até uma solução ótima global. Possui uma implementação relativamente fácil e é muito rápido, mas não tem prova de correção simples.

Uma das consquências disso é que às vezes ele pode ter um resultado distante do ótimo global.

O algoritmo guloso geralmente é utilizado em problemas de otimização, como: problema da mochila fracionária, problema do troco, caixeiro viajante e etc...

Existe um outro tipo de técnica para resolver problemas de otimização, chamada de **programação dinâmica**. Diferente da estratégia gulosa essa técnica explora todas as alternativas, podendo prever a próxima decisão e assim ele pode se arrepender e voltar nas decisões. Em consequência disso é um algoritmo muito mais lento que o guloso, mas tem prova de correção simples.

Neste repositório teremos, por hora, somente a implementação utilizando a estatégia gulosa.

## Problema do Caixeiro Viajante
É um problema de otimização que tenta determinar o menor percusso para percorrer uma série de cidades. Pode-se dizer que é um problema NP-completo que tem Tempo Polinomial não Determinístico.

Abaixo temos uma imagem que exemplifica o problema:

<img src="https://upload.wikimedia.org/wikipedia/commons/9/9f/Example_The_travelling_salesman_problem_%28TSP%29.gif" width="480">

Na figura, temos a representação das cidades pelos vértices e as ligações entre elas representadas pelas arestas, cada uma com um peso(distância).