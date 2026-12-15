# Como o TCP/IP funciona

TCP/IP não é um único protocolo: é uma pilha. O **IP** entrega pacotes entre redes, sem garantir que cheguem. O **TCP** usa essa entrega imperfeita para construir uma comunicação confiável e ordenada entre aplicações.

## Abertura de conexão TCP

Antes de trocar dados, cliente e servidor fazem o *three-way handshake*:

1. Cliente envia **SYN**: "quero conversar".
2. Servidor responde **SYN-ACK**: "aceito, pode enviar".
3. Cliente confirma com **ACK**.

Cada lado escolhe um número de sequência inicial. É esse número que permite ordenar os bytes e perceber o que faltou.

## Confiabilidade

- O receptor confirma os bytes recebidos com **ACKs**.
- Se uma confirmação não chega, o emissor **retransmite**.
- Dados fora de ordem são reorganizados antes de chegar à aplicação.
- Ao final, a conexão é encerrada de forma controlada com **FIN** ou interrompida com **RST**.

## Controle de fluxo e de congestionamento

São dois freios diferentes:

- **Controle de fluxo:** o receptor anuncia quanto espaço tem no buffer (janela de recepção). Isso evita afogar um receptor lento.
- **Controle de congestionamento:** o emissor estima quanto a rede aguenta. Ele começa devagar (*slow start*), acelera enquanto tudo chega e reduz a velocidade quando detecta perda ou atraso crescente.

Por isso uma transferência TCP pode demorar alguns segundos para atingir a velocidade máxima e pode cair bruscamente quando há perda de pacotes, mesmo que a banda contratada seja alta.

## TCP x UDP

| Característica | TCP | UDP |
| --- | --- | --- |
| Conexão | Estabelece antes de enviar | Envia sem estabelecer |
| Entrega | Confirmada e ordenada | Sem garantia |
| Retransmissão | Automática | Responsabilidade da aplicação |
| Latência | Maior | Menor |
| Usos típicos | Web, e-mail, arquivos, SSH | DNS, voz, vídeo ao vivo, jogos |

## Portas e sockets

Um socket combina endereço IP e porta. O IP encontra a máquina; a porta encontra o serviço. Exemplos: `192.168.1.10:443` é o serviço HTTPS naquela máquina. Portas efêmeras são escolhidas temporariamente pelo cliente para cada conexão.
