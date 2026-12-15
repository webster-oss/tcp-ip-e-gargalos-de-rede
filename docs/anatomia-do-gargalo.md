# Anatomia de um gargalo de rede

Gargalo é o ponto mais lento do caminho. A velocidade percebida nunca passa do limite desse ponto, mesmo que todo o resto seja rápido. Um link de 500 Mb/s atrás de um Wi-Fi que entrega 40 Mb/s na prática se comporta como uma rede de 40 Mb/s.

## Cinco grandezas diferentes

| Grandeza | O que mede | Sintoma quando está ruim |
| --- | --- | --- |
| **Banda** | Capacidade máxima do enlace | Downloads lentos mesmo sozinho na rede |
| **Vazão (throughput)** | O que realmente passa | Velocidade real abaixo da contratada |
| **Latência** | Tempo de ida e volta | Clique demora a responder, jogo com atraso |
| **Jitter** | Variação da latência | Voz cortando, vídeo travando em chamadas |
| **Perda de pacotes** | Percentual que não chega | Retransmissões, quedas, lentidão no TCP |

## Onde o gargalo pode estar

1. **Dispositivo:** placa de rede antiga, CPU fraca, disco lento, antivírus inspecionando tudo.
2. **Wi-Fi:** distância, paredes, interferência de vizinhos, canal congestionado, banda de 2,4 GHz saturada.
3. **Cabeamento e switch:** cabo danificado negociando a 100 Mb/s em vez de 1 Gb/s, porta com erros.
4. **Roteador:** CPU fraca para NAT e firewall, filas cheias gerando **bufferbloat** — latência dispara quando alguém faz upload.
5. **Link do provedor:** plano contratado, congestionamento no bairro, upload muito menor que download.
6. **Servidor de destino:** aplicação lenta, banco de dados sobrecarregado, CDN distante.
7. **DNS:** a página "demora a começar" porque a resolução de nomes está lenta, embora a transferência seja rápida.

## Bufferbloat em uma frase

Quando o roteador guarda pacotes demais em filas enormes, a banda até é usada, mas cada pacote espera muito tempo na fila. O resultado é ping altíssimo durante downloads e uploads. Filas inteligentes (SQM/fq_codel/CAKE) e limites de banda um pouco abaixo do máximo ajudam a controlar isso.

## MTU e fragmentação

O MTU é o maior pacote que um enlace aceita sem fragmentar, normalmente 1500 bytes em Ethernet. Túneis VPN e PPPoE reduzem esse valor. MTU errado pode causar sintomas estranhos: sites pequenos abrem, transferências grandes travam. O TCP negocia o MSS para evitar fragmentação, mas configurações incorretas de firewall que bloqueiam ICMP podem quebrar a descoberta do MTU do caminho.
