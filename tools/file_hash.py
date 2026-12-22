#!/usr/bin/env python3
"""Calcula SHA-256 de um ficheiro local, sem acesso à rede."""
import hashlib
import sys
from pathlib import Path

def main():
    if len(sys.argv) != 2:
        print(f"Uso: python {Path(sys.argv[0]).name} <ficheiro>")
        return 2
    path = Path(sys.argv[1]).expanduser()
    if not path.is_file():
        print("Erro: ficheiro não encontrado.")
        return 1
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    print(f"Ficheiro: {path}")
    print(f"SHA-256: {digest.hexdigest()}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
