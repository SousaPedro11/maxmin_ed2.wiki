**Algortimo guloso** é uma técnica de algoritmos para resolver problemas de otimização, ela escolhe a cada iteração, o objeto mais "apetitoso" que vê pela frente. E este objeto passa a fazer parte da solução que o algoritmo constrói.

Ele toma decisões com base na iteração corrente, sem olhar as consequências futuras. Sua característica é jamais voltar atrás em suas decisões, cada escolha é definitiva.
Ele escolhe uma decisão ótima local esperando que leve até uma solução ótima global. Possui uma implementação relativamente fácil e é muito rápido, mas não tem prova de correção simples.

Uma das consquências disso é que às vezes ele pode ter um resultado distante do ótimo global.

O algoritmo guloso geralmente é utilizado em problemas de otimização, como: problema da mochila fracionária, problema do troco, caixeiro viajante e etc...

Existe um outro tipo de técnica para resolver problemas de otimização, chamada de **programação dinâmica**. Diferente da estratégia gulosa essa técnica explora todas as alternativas, podendo prever a próxima decisão e assim ele pode se arrepender e voltar nas decisões. Em consequência disso é um algoritmo muito mais lento que o guloso, mas tem prova de correção simples.

Neste repositório teremos, por hora, somente a implementação utilizando a estatégia gulosa.

# Problema do Caixeiro Viajante
É um problema de otimização que tenta determinar o menor percusso para percorrer uma série de cidades. Pode-se dizer que é um problema NP-completo que tem Tempo Polinomial não Determinístico.

Abaixo temos uma imagem que exemplifica o problema:

<img src="https://upload.wikimedia.org/wikipedia/commons/9/9f/Example_The_travelling_salesman_problem_%28TSP%29.gif" width="240">

Na figura, temos a representação das cidades pelos vértices e as ligações entre elas representadas pelas arestas, cada uma com um peso(distância). A solução do problema consiste em achar um circuito que possua a menor distância, começando numa cidade específica ou geralmente em uma qualquer, visitando cada cidade só uma vez e regressando a cidade inicial.

Uma das formas de resolver é utilizando a estratégia do vizinho mais próximo.

## Estratégia do Vizinho mais próximo
Este foi um dos primeiros algoritmos utilizados para solucionar o problema do caixeiro viajante.

O passos são:

1. Escolher um veŕtice inicial como o atual (arbitráriamente ou não).

2. Descobrir a aresta de menor distância que seja conectada ao vértice atual e a um não visitado V.

3. Fazer o vértice atual ser V (se desloca para o de menor distância).

4. Marcar V como visitado.

5. Se todos os vértices tiverem sido visitados, encerre o algoritmo. Senão volta para o passo 2.

A sequência dos Vértices visitados é a saída do algoritmo.

Como pode ser observado, esse algoritmo utiliza a estratégia gulosa, podendo gerar rotas mais longas que a ideal. Em geral, se as distâncias dos útimos passos são comparáveis em comprimento ao dos primeiros passos, o percurso é razoável, se eles são muito maiores, então é provável que existam rotas menores.

## Implementação em Java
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

+ Classe Auxiliar
```java
package guloso.tsp.util;

import java.util.ArrayList;

import guloso.tsp.Cidade;
import guloso.tsp.Rota;
import guloso.tsp.VizinhoMaisProximo;

public final class Utilitario {

    private Utilitario() {

    }

    public static String printaSeparador() {

        final StringBuilder sb = new StringBuilder();
        final int numSeparadores = 195;
        for (int i = 0; i < numSeparadores; i++) {
            sb.append("-");
        }
        return sb.toString();
    }

    public static void imprimeMenoresRotas(final Rota menorRota) {

        System.out.println(Utilitario.printaSeparador());
        System.out.println("Caminho mais curto até agora: " + VizinhoMaisProximo.menorRota);
        System.out.println("Distancia total: " + String.format("%.3f", menorRota.calculaDistanciaTotal()) + " Km");
        System.out.println();
    }

    public static Integer procuraIndice(final String input, final ArrayList<Cidade> array) {

        Integer indice = null;
        for (final Cidade cidade : array) {
            if (input.equalsIgnoreCase(cidade.getNome())) {
                indice = array.indexOf(cidade);
                break;
            }
        }
        return indice;
    }
}
```

+ Classe Teste
```java
package test;

import java.util.ArrayList;
import java.util.Arrays;

import org.testng.annotations.Test;

import guloso.tsp.Cidade;
import guloso.tsp.VizinhoMaisProximo;
import guloso.tsp.util.Utilitario;

public class TesteVizinhoProximo {

    private static final ArrayList<Cidade> cidadesIniciais = new ArrayList<>(Arrays.asList(
                    new Cidade("Acará - PA", -1.95383, -48.1985),// 9028,882 sem voltar
                    new Cidade("Belém - PA", -1.4554, -48.4898),// 9145,136 sem voltar
                    new Cidade("Salvador - BA", -12.9718, -38.5011),// 9425,681 sem voltar
                    new Cidade("Garanhuns - PE", -8.88243, -36.4966),// 9028,882 sem voltar
                    new Cidade("Florianópolis - SC", -27.5945, -48.5477),// 9206,440 sem voltar
                    new Cidade("Fortaleza - CE", -3.71664, -38.5423),// 9028,882 sem voltar
                    new Cidade("Diamantina - MG", -18.2413, -43.6031),// 9425,681 sem voltar
                    new Cidade("Petrópolis - RJ", -22.52, -43.1926),// 9206,440 sem voltar
                    new Cidade("Farroupilha - RS", -29.2227, -51.3419),// 9046,385 sem voltar
                    new Cidade("Oiapoque - AP", 3.84074, -51.8331)));// 9046,385 sem voltar

    /**
     * Teste de entrada aleatória, definida pela entrada null
     */
    @Test()
    public void TSPMenorRota() {

        Utilitario.imprimeMenoresRotas(new VizinhoMaisProximo()
                        .encontraMenorRota(TesteVizinhoProximo.cidadesIniciais, null));
        System.out.println("\n");
    }

    @Test
    public void rotaAcara() {

        final String input = "Acará - PA";

        this.calculaRota(input);
    }

    @Test
    public void rotaSalvador() {

        final String input = "Salvador - BA";

        this.calculaRota(input);
    }

    @Test
    public void rotaGaranhuns() {

        final String input = "Garanhuns - PE";

        this.calculaRota(input);
    }

    @Test
    public void rotaBelém() {

        final String input = "Belém - PA";

        this.calculaRota(input);
    }

    @Test
    public void rotaMarituba() {

        final String input = "Marituba - PA";

        this.calculaRota(input);
    }

    public void calculaRota(final String input) {

        final Integer procuraIndice = Utilitario.procuraIndice(input, TesteVizinhoProximo.cidadesIniciais);

        if (procuraIndice != null) {

            Utilitario.imprimeMenoresRotas(
                            new VizinhoMaisProximo()
                                            .encontraMenorRota(TesteVizinhoProximo.cidadesIniciais,
                                                            TesteVizinhoProximo.cidadesIniciais
                                                                            .get(procuraIndice)));
            System.out.println("");
        } else {
            VizinhoMaisProximo.imprimeListaInicial(TesteVizinhoProximo.cidadesIniciais, input);
            System.out.println("\"" + input + "\" não consta na lista!");
            System.out.println("\n");
        }
    }
}
```
# Problema do Troco
## Implmentação em Java
+ Classe GulosoTrocoImpl

```java
package guloso.troco;

import java.text.DecimalFormat;

public final class GulosoTrocoImpl {

	private static String nomeMoeda;

	private static StringBuilder result = null;

	private GulosoTrocoImpl() {

	}

	/**
	* Calcula o troco a ser entregue de acordo com o valor da conta e o valor pago
	*
	* @param valorConta
	* @param valorPago
	* @return String resultado
	*/
	public static String calculaTroco(final double valorConta, final double valorPago) {

		String resultado;

		GulosoTrocoImpl.result = new StringBuilder();
		final DecimalFormat formatador = new DecimalFormat("###,##0.00");

		GulosoTrocoImpl.result.append("TRANSAÇÃO").append("\n");
		GulosoTrocoImpl.result.append("Valor da conta: ").append(formatador.format(valorConta)).append("\n");
		GulosoTrocoImpl.result.append("Valor pago: ").append(formatador.format(valorPago)).append("\n\n");

		GulosoTrocoImpl.result.append("RESULTADO").append("\n");

		if (valorPago < valorConta) {
			GulosoTrocoImpl.result.append("Pagamento insuficiente! Faltam R$").append(formatador.format(valorConta - valorPago)).append("\n");

			resultado = GulosoTrocoImpl.result.toString();

		} else if (valorPago == valorConta) {
			GulosoTrocoImpl.result.append("Não há troco!").append("\n");

			resultado = GulosoTrocoImpl.result.toString();

		} else {
			final int cedula[] = { 100, 50, 20, 10, 5, 2, 1 };// de R$1 presente apenas para fins de cálculo

			final int moeda[] = { 50, 25, 10, 5, 1 };

			final double troco = valorPago - valorConta;

			int valor;

			GulosoTrocoImpl.result.append("Troco = R$").append(formatador.format(troco)).append("\n\n");

			// calcula a quantidade de cédulas
			valor = (int) troco;

			GulosoTrocoImpl.nomeMoeda = "cédula";

			GulosoTrocoImpl.calculaQuantidade(valor, cedula);

			// calcula parte fracionaria
			valor = (int) Math.round((troco - (int) troco) * 100);

			// calcula a quantidade de moedas
			GulosoTrocoImpl.nomeMoeda = "moeda";

			GulosoTrocoImpl.calculaQuantidade(valor, moeda);

			resultado = GulosoTrocoImpl.result.toString();
		}
		return resultado;
	}

	/**
	* Calcula a quantidade de cédulas e/ou moedas do troco
	*
	* @param valor
	* @param tipoMoeda
	*/
	private static void calculaQuantidade(int valor, final int[] tipoMoeda) {

		int quantidade = 0;
		int i = 0;

		while (valor != 0) {
			quantidade = valor / tipoMoeda[i]; // calcula a quantidade de cedulas/moedas
			if (quantidade != 0) {
				if (valor != 1) {
					GulosoTrocoImpl.result.append(quantidade).append(" ").append(GulosoTrocoImpl.nomeMoeda);
				} else {
					GulosoTrocoImpl.result.append(quantidade).append(" ").append("moeda");
				}
				
				if (quantidade > 1) {
					GulosoTrocoImpl.result.append("s");
				}

				if (!GulosoTrocoImpl.nomeMoeda.equalsIgnoreCase("moeda")) {
					GulosoTrocoImpl.result.append(" de R$");
					GulosoTrocoImpl.result.append(tipoMoeda[i]).append("\n");
				} else {
					GulosoTrocoImpl.result.append(" de ");
					GulosoTrocoImpl.result.append(tipoMoeda[i]).append(" centavo");

					if (tipoMoeda[i] > 1) {
						GulosoTrocoImpl.result.append("s");
					}

					GulosoTrocoImpl.result.append("\n");
				}

				valor = valor % tipoMoeda[i]; // resto
			}
			i = i + 1; // próxima cedula/moeda
		}
	}
}
```
+ Classe Teste

```java
package test;

import org.testng.annotations.Test;

import guloso.troco.GulosoTrocoImpl;

public class TesteGulosoTroco {

	double valorConta;

	double valorPago;

	@Test
	private void pagamentoInteiroMaior() {

		this.valorConta = 100;
		this.valorPago = 108;

		System.out.println("1 - Teste pagamentoInteiroMaior");
		System.out.println(GulosoTrocoImpl.calculaTroco(this.valorConta, this.valorPago));
	}

	@Test(dependsOnMethods = "pagamentoInteiroMaior")
	private void pagamentoFracionadoMaior() {

		this.valorConta = 100.62;
		this.valorPago = 103.65;

		System.out.println("\n2 - Teste pagamentoFracionadoMaior");
		System.out.println(GulosoTrocoImpl.calculaTroco(this.valorConta, this.valorPago));
	}

	@Test(dependsOnMethods = "pagamentoInteiroMaior")
	private void pagamentoFracionadoMaior1() {

		this.valorConta = 100.62;
		this.valorPago = 199.40;

		System.out.println("\n2 - Teste pagamentoFracionadoMaior1");
		System.out.println(GulosoTrocoImpl.calculaTroco(this.valorConta, this.valorPago));
	}

	@Test(dependsOnMethods = "pagamentoFracionadoMaior")
	private void pagamentoIgual() {

		this.valorConta = 100.35;
		this.valorPago = 100.35;

		System.out.println("\n3 - Teste pagamentoIgual");
		System.out.println(GulosoTrocoImpl.calculaTroco(this.valorConta, this.valorPago));
	}

	@Test(dependsOnMethods = "pagamentoIgual")
	private void pagamentoMenor() {

		this.valorConta = 100.35;
		this.valorPago = 92;

		System.out.println("\n4 - Teste pagamentoMenor");
		System.out.println(GulosoTrocoImpl.calculaTroco(this.valorConta, this.valorPago));
	}
}
```