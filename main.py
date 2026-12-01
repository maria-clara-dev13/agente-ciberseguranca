
from pathlib import Path
import shutil
import subprocess
import sys


# Diretório principal do projeto
PROJECT_ROOT = Path(__file__).resolve().parent

# Arquivos necessários para o agente funcionar
REQUIRED_FILES = [
    PROJECT_ROOT / ".agents" / "skills" / "analise-vulnerabilidades" / "SKILL.md",
    PROJECT_ROOT / "knowledge" / "sql-injection.md",
    PROJECT_ROOT / "knowledge" / "seguranca-web.md",
    PROJECT_ROOT / "knowledge" / "mitigacoes.md",
]


def verificar_arquivos():
    """Verifica se os arquivos essenciais do projeto existem."""

    print("\n=== VERIFICACAO DO PROJETO ===\n")

    arquivos_ausentes = []

    for arquivo in REQUIRED_FILES:
        if arquivo.is_file():
            print(f"[OK] {arquivo.relative_to(PROJECT_ROOT)}")
        else:
            print(f"[ERRO] {arquivo.relative_to(PROJECT_ROOT)}")
            arquivos_ausentes.append(arquivo)

    if arquivos_ausentes:
        print("\nExistem arquivos obrigatorios ausentes.")
        return False

    print("\nTodos os arquivos necessarios foram encontrados.")
    return True


def iniciar_hermes():
    """Inicia o Hermes Agent dentro da pasta do projeto."""

    if shutil.which("hermes") is None:
        print("\n[ERRO] Hermes nao foi encontrado no PATH.")
        print("Verifique a instalacao do Hermes Agent.")
        return

    print("\n=== INICIANDO HERMES AGENT ===")
    print("Para encerrar a sessao, pressione Ctrl+C.\n")

    try:
        subprocess.run(
            ["hermes"],
            cwd=PROJECT_ROOT,
            check=False
        )
    except KeyboardInterrupt:
        print("\nSessao encerrada pelo usuario.")
    except OSError as erro:
        print(f"\nNao foi possivel iniciar o Hermes: {erro}")


def main():
    print("AGENTE DE CIBERSEGURANCA")
    print("========================")

    if not verificar_arquivos():
        sys.exit(1)

    iniciar_hermes()


if __name__ == "__main__":
    main()
