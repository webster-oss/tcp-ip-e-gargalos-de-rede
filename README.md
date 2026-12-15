# TCP/IP e Gargalos de Rede

Repositório de estudos de **Webster Alencar** sobre o funcionamento do TCP/IP e sobre como identificar gargalos que deixam uma rede lenta, instável ou com travamentos.

A ideia central é separar sintomas que costumam ser confundidos: falta de banda, latência alta, jitter, perda de pacotes, Wi-Fi fraco, servidor sobrecarregado e problema de DNS produzem experiências parecidas para o usuário, mas exigem correções diferentes.

## Temas estudados

- Como o TCP estabelece conexão, confirma entregas e retransmite dados
- Diferenças práticas entre TCP e UDP
- Banda, vazão (throughput), latência, jitter e perda de pacotes
- Congestionamento, janela TCP e bufferbloat
- MTU, fragmentação e descoberta do caminho
- Medição com ping, traceroute, iperf3 e análise de tráfego
- Wi-Fi, cabeamento, switches e roteadores como possíveis gargalos

## Conteúdo

| Pasta | Descrição |
| --- | --- |
| [`docs/`](docs/) | Conceitos e método de diagnóstico |
| [`laboratorios/`](laboratorios/) | Experimentos reproduzíveis em rede local |
| [`scripts/`](scripts/) | Coleta simples de latência e perda |

## Guias

- [Como o TCP/IP funciona](docs/como-tcp-ip-funciona.md)
- [Anatomia de um gargalo de rede](docs/anatomia-do-gargalo.md)
- [Método para diagnosticar rede lenta](docs/diagnostico-rede-lenta.md)
- [Laboratório de medição com iperf3](laboratorios/medicao-com-iperf3.md)

> Medições devem ser feitas na própria rede ou com autorização. Testes de vazão consomem banda e podem afetar outros usuários.
