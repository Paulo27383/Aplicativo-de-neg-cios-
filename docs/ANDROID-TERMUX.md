# Preparar Android e Termux

## Instalação
Instala Termux preferencialmente pelo F-Droid ou pela página oficial do projeto:
- https://f-droid.org/packages/com.termux/
- https://github.com/termux/termux-app

Evita APKs de sites desconhecidos. Mantém Termux atualizado.

## Configuração inicial

Abre o Termux e executa:

```bash
pkg update && pkg upgrade
pkg install python git openssh curl jq dnsutils whois
```

Para obter o laboratório:

```bash
git clone https://github.com/Paulo27383/Aplicativo-de-neg-cios-.git
cd Aplicativo-de-neg-cios-
```

Executa os scripts:

```bash
python tools/domain_recon.py example.com
python tools/file_hash.py caminho/para/ficheiro
```

Substitui `example.com` por um domínio teu ou autorizado.

## Boas práticas no telemóvel
- Não precisas de root para os exercícios deste repositório.
- Fecha ferramentas que não estás a utilizar.
- Não executes scripts desconhecidos sem ler o conteúdo.
- Não partilhes a saída de comandos se contiver dados privados.
- O consumo de bateria e memória depende do dispositivo e das tarefas.
