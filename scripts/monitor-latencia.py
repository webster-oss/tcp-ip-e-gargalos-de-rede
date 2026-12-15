"""Monitor simples de latência e perda usando o comando ping do sistema.

Uso:
    python monitor-latencia.py 192.168.1.1
    python monitor-latencia.py 1.1.1.1 --quantidade 20

Funciona no Windows e no Linux. Não envia tráfego além dos pings pedidos.
"""

import argparse
import platform
import re
import subprocess


def medir(alvo: str, quantidade: int) -> None:
    sistema = platform.system().lower()
    if sistema == "windows":
        comando = ["ping", "-n", str(quantidade), alvo]
        padrao_tempo = r"(?:tempo|time)[=<](\d+)\s*ms"
    else:
        comando = ["ping", "-c", str(quantidade), alvo]
        padrao_tempo = r"time[=<]([\d.]+)\s*ms"

    resultado = subprocess.run(comando, capture_output=True, text=True)
    tempos = [float(t) for t in re.findall(padrao_tempo, resultado.stdout, re.IGNORECASE)]

    recebidos = len(tempos)
    perda = 100.0 * (quantidade - recebidos) / quantidade if quantidade else 0.0

    print(f"Alvo: {alvo}")
    print(f"Enviados: {quantidade} | Recebidos: {recebidos} | Perda: {perda:.0f}%")
    if tempos:
        print(f"Latência mínima: {min(tempos):.1f} ms")
        print(f"Latência média : {sum(tempos) / len(tempos):.1f} ms")
        print(f"Latência máxima: {max(tempos):.1f} ms")
        variacao = max(tempos) - min(tempos)
        print(f"Variação (máx-mín): {variacao:.1f} ms")
    else:
        print("Nenhuma resposta recebida. Verifique endereço, rota e firewall.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("alvo", help="IP ou nome a testar, ex.: 192.168.1.1")
    parser.add_argument("--quantidade", type=int, default=10, help="Número de pings")
    args = parser.parse_args()
    medir(args.alvo, args.quantidade)
