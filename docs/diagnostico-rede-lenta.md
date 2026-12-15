# Método para diagnosticar rede lenta

Diagnóstico bom é eliminação organizada: testar um trecho por vez e comparar. Trocar configurações aleatórias costuma mascarar a causa.

## Passo 1: definir o sintoma

- É lento sempre ou só em horário de pico?
- Afeta um aparelho, um cômodo ou a casa/empresa inteira?
- É download, upload, chamada de vídeo, jogo ou abertura de sites?
- Começou depois de alguma mudança?

## Passo 2: separar Wi-Fi de internet

1. Teste no Wi-Fi, no local do problema.
2. Teste perto do roteador.
3. Teste com cabo de rede direto no roteador.

Se no cabo fica rápido, o gargalo é o Wi-Fi ou o aparelho, não o provedor.

## Passo 3: medir latência em camadas

```powershell
ping <gateway>      # rede local
ping 1.1.1.1        # saída para a internet
ping exemplo.com    # inclui resolução DNS no início
```

- Gateway com ping alto ou perda: problema local (Wi-Fi, cabo, switch).
- Gateway bom e IP externo ruim: roteador, link ou provedor.
- IP bom e nome lento para resolver: DNS.

## Passo 4: medir sob carga

Rode um ping contínuo para o gateway e para um IP externo enquanto inicia um download ou upload grande. Se a latência explodir só sob carga, suspeite de bufferbloat ou de upload saturado.

## Passo 5: verificar negociação e erros

- A placa negociou 100 Mb/s ou 1 Gb/s?
- O Wi-Fi está em 2,4 GHz ou 5 GHz? Qual a intensidade do sinal?
- Há outros aparelhos consumindo banda (backup, atualização, streaming)?
- O roteador está quente, com CPU alta ou firmware antigo?

## Passo 6: registrar antes e depois

Anote horário, aparelho, tipo de conexão, ping, perda, download e upload. Sem registro, qualquer "melhorou" vira achismo. Com registro, dá para comparar e provar onde estava o gargalo.
