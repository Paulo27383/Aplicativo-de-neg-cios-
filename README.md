# WYZEN CYBER LAB

Laboratório pessoal de OSINT, cibersegurança defensiva e aprendizagem prática, com foco em Android/Termux.

> **Uso responsável:** trabalha apenas com os teus próprios dispositivos, domínios, redes e ficheiros, ou com autorização explícita. Este repositório não recolhe palavras-passe, não executa exploração automática e não faz varrimentos de terceiros.

## Começar

1. Lê [Regras de utilização](docs/REGRAS-DE-UTILIZACAO.md).
2. Configura o Android com [Termux](docs/ANDROID-TERMUX.md).
3. Consulta o [catálogo de ferramentas](docs/FERRAMENTAS.md).
4. Segue os [laboratórios práticos](labs/README.md).
5. Usa os scripts locais em `tools/`.

## Módulos

| Módulo | O que vais aprender |
|---|---|
| OSINT | Pesquisa de domínios, usernames públicos, fontes abertas e correlação |
| Redes | DNS, IP, HTTP, TLS e diagnóstico da tua rede |
| Linux | Terminal, permissões, processos, SSH e Git |
| Forense | Hashes, metadados e preservação de evidências |
| Web/API | HTTP, cabeçalhos, TLS e boas práticas de segurança |
| Defesa | Higiene digital, análise de indicadores e resposta inicial |

## Ferramentas incluídas

- `tools/domain_recon.py`: consulta DNS e RDAP de um domínio indicado.
- `tools/file_hash.py`: calcula SHA-256 de um ficheiro local.
- `tools/termux_setup.sh`: instala utilitários básicos no Termux.

## Plataformas externas

Ver [Ferramentas e recursos](docs/FERRAMENTAS.md). As plataformas externas podem exigir conta, limites de utilização ou ter funcionalidades pagas.

## Estrutura

```
docs/       guias e regras
labs/       exercícios passo a passo
tools/      scripts locais e seguros
```

## Objetivo

Aprender a investigar informação pública, compreender sistemas e melhorar a segurança — sem invadir contas, redes ou dispositivos.
