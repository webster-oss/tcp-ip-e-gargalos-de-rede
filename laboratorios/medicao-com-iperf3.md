# Laboratório: medição de vazão com iperf3

O iperf3 mede a vazão real entre duas máquinas. Ele é ideal para descobrir se o gargalo está dentro da rede local, sem depender de sites de teste de velocidade.

## Ambiente

- Duas máquinas na mesma rede: uma será o servidor, outra o cliente.
- De preferência, teste primeiro com as duas no cabo. Depois repita com uma no Wi-Fi e compare.

## Instalação

**Ubuntu/Debian:**

```bash
sudo apt update
sudo apt install iperf3
```

**Windows:** baixe o executável do iperf3 e execute pelo terminal na pasta do arquivo.

## Execução

Na máquina servidora:

```bash
iperf3 -s
```

Na máquina cliente:

```bash
iperf3 -c <IP-do-servidor>
```

## Testes úteis

```bash
# Upload do cliente para o servidor, por 20 segundos
iperf3 -c <IP> -t 20

# Sentido inverso (download para o cliente)
iperf3 -c <IP> -R

# Várias conexões TCP em paralelo
iperf3 -c <IP> -P 4

# UDP com taxa alvo, para observar jitter e perda
iperf3 -c <IP> -u -b 50M
```

## Como interpretar

- **Cabo x cabo perto de 940 Mb/s:** rede gigabit saudável.
- **Resultado preso perto de 94 Mb/s:** algo negociou a 100 Mb/s (cabo, porta ou placa).
- **Wi-Fi muito abaixo do cabo:** gargalo sem fio, comum longe do roteador.
- **UDP com perda alta:** enlace saturado ou instável; chamadas e jogos sofrem primeiro.
- **Retransmissões TCP muitas:** perda ou congestionamento no caminho.

Registre cada teste com data, máquinas, tipo de conexão e resultado. A comparação entre cenários é o que transforma medição em diagnóstico.
