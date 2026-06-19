import argparse
import argparse
import sys
from urllib.parse import urlparse

def validar_url(url):
    """
    Validar a estrutura basica da url
    Garante que tem o esquema (http/https) e o netloc (dominio)
    """
    parsed = urlparse(url)
    if not parsed.scheme or not parsed.netloc:
        return False
    if parsed.scheme not in ['http', 'https']:
        return False
    return True

def main():
    # 1. Configurar analisador de argumentos
    parser = argparse.ArgumentParser(
        description="Web Vulnerability Scanner - Ferramenta de Analise de Segurance Web"
    )
    parser.add_argument(
        "url",
        help="URL alvo do scanner (ex: https://example.com)"
    )

    args = parser.parse_args()
    target_url = args.url

    # 2. Executar validacao
    if not validar_url(target_url):
        print(f"[-] Erro: A URL '{target_url}' e invalida.")
        print("[*] Certifique-se de que incluye o protocolo (ex: https://...)")
        sys.exit(1)

    print(f"[*] A iniciar scan em: {target_url}\n")
    print("-" * 50)

    # 3. Placeholders para chamadas de modulos futuros
    # Cada um destes blocos sera substituido por chamadas de modulos reais nas proximas fases.print

    # Fase 2 - HTTPS/SSL
    print("[*] Fase 2: A verificar suporte HTTPS/SSL...")
    # TODO: ssl_check.check(target_url)

    # Fase 3 - Headers
    print("[*] Fase 3: A analisar cabecalhos HTTP...")
    # TODO: headers.analyze(target_url)

    # Fase 4 - Diretorios
    print("[*] Fase 4: A escanear diretorios...")
    # TODO: directories.scan(target_url)

    # Fase 5 & 6 - Formularios & Login
    print("[*] Fase 5 & 6: A analisar formularios e paginas de login...")
    # TODO: forms.scan(target_url)

    # Fase 7 - Tecnologias
    print("[*] Fase 7: A detetar tecnologias...")
    # TODO: headers.detect_tech(target_url)

    # Fase 8 - Relatorio Final
    print("[*] Fase 8: A gerar relatorio final...")
    # TODO: report.save()

    print("-" * 50)
    print("[+] Scan concluido com sucesso!")

if __name__ == "__main__":
    main()