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

<img src="https://upload.wikimedia.org/wikipedia/commons/9/9f/Example_The_travelling_salesman_problem_%28TSP%29.gif" width="240">

Na figura, temos a representação das cidades pelos vértices e as ligações entre elas representadas pelas arestas, cada uma com um peso(distância). A solução do problema consiste em achar um circuito que possua a menor distância, começando numa cidade específica ou geralmente em uma qualquer, visitando cada cidade só uma vez e regressando a cidade inicial.

Uma das formas de resolver é utilizando a estratégia do vizinho mais próximo.

### Vizinho mais próximo
Este foi um dos primeiros algoritmos utilizados para solucionar o problema do caixeiro viajante.

O passos são:

1. Escolher um veŕtice inicial como o atual (arbitráriamente ou não).

2. Descobrir a aresta de menor distância que seja conectada ao vértice atual e a um não visitado V.

3. Fazer o vértice atual ser V (se desloca para o de menor distância).

4. Marcar V como visitado.

5. Se todos os vértices tiverem sido visitados, encerre o algoritmo. Senão volta para o passo 2.

A sequência dos Vértices visitados é a saída do algoritmo.

Como pode ser observado, esse algoritmo utiliza a estratégia gulosa, podendo gerar rotas mais longas que a ideal. Em geral, se as distâncias dos útimos passos são comparáveis em comprimento ao dos primeiros passos, o percurso é razoável, se eles são muito maiores, então é provável que existam rotas menores.

### Implementação
A implementação do algoritmo foi feita em Java utilizando Orientação a objetos e sintaxe do Java 8.
Portanto, o entendimento é um pouco mais demorado do que se fosse implementada em Python ou C++.

+ Classe Cidade
```java
package guloso.tsp;

public class Cidade {

    private static final double raioEquatorialTerra = 6378.1370D;

    private static final double grausRadianos = Math.PI / 180D;

    private final double longitude;

    private final double latitude;

    private final String nome;

    public Cidade(final String nome, final double latitude, final double longitude) {

        this.longitude = longitude * Cidade.grausRadianos;
        this.latitude = latitude * Cidade.grausRadianos;
        this.nome = nome;
    }

    public double getLongitude() {

        return this.longitude;
    }

    public double getLatitude() {

        return this.latitude;
    }

    public String getNome() {

        return this.nome;
    }

    public double medeDistancia(final Cidade cidade) {

        final double deltaLongitude = (cidade.getLongitude() - this.getLongitude());
        final double deltaLatitude = (cidade.getLatitude() - this.getLatitude());
        final double a = Math.pow(Math.sin(deltaLatitude / 2D), 2D) +
                        (Math.cos(this.getLatitude()) * Math.cos(cidade.getLatitude()) * Math.pow(Math.sin(deltaLongitude / 2D), 2D));
        return Cidade.raioEquatorialTerra * 2D * Math.atan2(Math.sqrt(a), Math.sqrt(1D - a));
    }

    @Override
    public String toString() {

        return this.nome;
    }
}
```

+ Classe Rota
```java
package guloso.tsp;

import java.util.ArrayList;
import java.util.Arrays;

public class Rota {

    private final ArrayList<Cidade> cidades = new ArrayList<>();

    public static double distanciaInicioFim;

    public Rota(final ArrayList<Cidade> cidades) {

        this.cidades.addAll(cidades);
    }

    public ArrayList<Cidade> getCidades() {

        return this.cidades;
    }

    public double calculaDistanciaTotal() {

        final int tamCidade = this.getCidades().size();

        Rota.distanciaInicioFim = VizinhoMaisProximo.cidadefinal.medeDistancia(VizinhoMaisProximo.cidadeinicial);

        return (this.getCidades().stream()
                        .mapToDouble(x -> {
                            final int indiceCidade = this.getCidades().indexOf(x);
                            double retorno = 0;
                            if (indiceCidade < (tamCidade - 1)) {
                                retorno = x.medeDistancia(this.getCidades().get(indiceCidade + 1));
                            }
                            return retorno;
                        }).sum() + this.getCidades().get(tamCidade - 1).medeDistancia(this.getCidades().get(0)))
                        + Rota.distanciaInicioFim;
    }

    public double calculaDistanciaInicial() {

        final int tamCidade = this.getCidades().size();

        return (this.getCidades().stream()
                        .mapToDouble(x -> {
                            final int indiceCidade = this.getCidades().indexOf(x);
                            double retorno = 0;
                            if (indiceCidade < (tamCidade - 1)) {
                                retorno = x.medeDistancia(this.getCidades().get(indiceCidade + 1));
                            }
                            return retorno;
                        }).sum() + this.getCidades().get(tamCidade - 1).medeDistancia(this.getCidades().get(0)));
    }

    @Override
    public String toString() {

        return Arrays.toString(this.cidades.toArray());
    }
}
```

+ Classe VizinhoMaisPróximo
```java
package guloso.tsp;

import java.util.ArrayList;
import java.util.Arrays;

import guloso.tsp.util.Utilitario;

public class VizinhoMaisProximo {

    public static Cidade cidadeinicial = null;

    public static Cidade cidadefinal = null;

    public static final ArrayList<Cidade> menorRota = new ArrayList<>();

    @SuppressWarnings("unchecked")
    public Rota encontraMenorRota(final ArrayList<Cidade> cidadesIniciais, final Cidade input) {

        final ArrayList<Cidade> cidades = (ArrayList<Cidade>) cidadesIniciais.clone();

        final ArrayList<Cidade> cidadesMenorRota = new ArrayList<>();

        Cidade cidade = null;

        if (input == null) {
            VizinhoMaisProximo.cidadeinicial = cidades.get((int) (cidades.size() * Math.random()));
        } else {
            VizinhoMaisProximo.cidadeinicial = input;
        }
        VizinhoMaisProximo.imprimeListaInicial(cidades, VizinhoMaisProximo.cidadeinicial.toString());

        cidade = VizinhoMaisProximo.cidadeinicial;
        this.atualizaRotas(cidadesMenorRota, cidades, cidade);

        while (cidades.size() >= 1) {
            cidade = this.proximaCidade(cidades, cidade);
            this.atualizaRotas(cidadesMenorRota, cidades, cidade);
        }

        VizinhoMaisProximo.menorRota.clear();
        VizinhoMaisProximo.menorRota.addAll(cidadesMenorRota);
        VizinhoMaisProximo.menorRota.add(VizinhoMaisProximo.cidadeinicial);
        System.out.println("Cidades visitadas (retorno) ==> " + Arrays.toString(VizinhoMaisProximo.menorRota.toArray()));

        VizinhoMaisProximo.cidadefinal = cidade;
        return new Rota(cidadesMenorRota);
    }

    public static void imprimeListaInicial(final ArrayList<Cidade> cidades, final String input) {

        System.out.println("Rota iniciada em: ".toUpperCase() + input.toString().toUpperCase());
        System.out.println(Utilitario.printaSeparador());
        System.out.println("Lista inicial de cidades: ==> " + Arrays.toString(cidades.toArray()));
        System.out.println("Distancia total nessa ordem : " + String.format("%.3f", new Rota(cidades).calculaDistanciaInicial()) + " Km");
        System.out.println(Utilitario.printaSeparador());
    }

    private void atualizaRotas(final ArrayList<Cidade> cidadesMenorRota, final ArrayList<Cidade> cidades, final Cidade cidade) {

        cidadesMenorRota.add(cidade);
        cidades.remove(cidade);
        System.out.println("Cidades visitadas ==> " + Arrays.toString(cidadesMenorRota.toArray()));
        System.out.println("Cidades restantes     ==> " + Arrays.toString(cidades.toArray()) + "\n");
    }

    private Cidade proximaCidade(final ArrayList<Cidade> cidades, final Cidade cidade) {

        return cidades.stream().min((cidade1, cidade2) -> {
            int flag = 0;
            if (cidade1.medeDistancia(cidade) < cidade2.medeDistancia(cidade)) {
                flag = -1;
            } else if (cidade1.medeDistancia(cidade) > cidade2.medeDistancia(cidade)) {
                flag = 1;
            }
            return flag;
        }).get();
    }
}
```