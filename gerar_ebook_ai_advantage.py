from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


DEFAULT_TEMPLATE = "AI_Advantage_Protocol_Ebook_PTBR.md"
DEFAULT_OUTPUT = "AI_Advantage_Protocol_Ebook_PTBR_python.md"


def load_template(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(
            f"Template nao encontrado: {path}\n"
            "Crie o arquivo base ou passe --template com um caminho valido."
        )
    return path.read_text(encoding="utf-8")


def validate_content(content: str) -> dict[str, int]:
    pages = len(re.findall(r"^##\s+P[aá]gina\s+\d+", content, flags=re.MULTILINE))
    images = len(re.findall(r"^\*\*Imagem\s+[1-4]", content, flags=re.MULTILINE))
    diagrams = content.count("```mermaid")
    checklists = len(re.findall(r"Checklist", content, flags=re.IGNORECASE))
    return {
        "pages": pages,
        "images": images,
        "diagrams": diagrams,
        "checklists": checklists,
    }


def write_markdown(content: str, output_path: Path) -> None:
    output_path.write_text(content, encoding="utf-8")


def write_html(content: str, html_path: Path) -> bool:
    try:
        import markdown  # type: ignore
    except ImportError:
        return False

    html_body = markdown.markdown(
        content,
        extensions=["fenced_code", "tables", "toc"],
    )
    html = (
        "<!doctype html>\n"
        "<html lang='pt-BR'>\n"
        "<head>\n"
        "  <meta charset='utf-8' />\n"
        "  <meta name='viewport' content='width=device-width, initial-scale=1' />\n"
        "  <title>AI Advantage Protocol</title>\n"
        "  <style>\n"
        "    body { font-family: Arial, sans-serif; max-width: 980px; margin: 40px auto; line-height: 1.6; padding: 0 20px; }\n"
        "    h1, h2, h3 { line-height: 1.2; }\n"
        "    code { background: #f4f4f4; padding: 2px 4px; border-radius: 4px; }\n"
        "    pre { background: #111; color: #eee; padding: 14px; border-radius: 8px; overflow-x: auto; }\n"
        "    blockquote { border-left: 4px solid #00a3ff; margin-left: 0; padding-left: 12px; color: #444; }\n"
        "  </style>\n"
        "</head>\n"
        "<body>\n"
        f"{html_body}\n"
        "</body>\n"
        "</html>\n"
    )
    html_path.write_text(html, encoding="utf-8")
    return True


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Gera o e-book AI Advantage Protocol a partir de um template Markdown."
    )
    parser.add_argument(
        "--template",
        type=Path,
        default=Path(DEFAULT_TEMPLATE),
        help=f"Arquivo base do e-book (padrao: {DEFAULT_TEMPLATE})",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(DEFAULT_OUTPUT),
        help=f"Arquivo Markdown de saida (padrao: {DEFAULT_OUTPUT})",
    )
    parser.add_argument(
        "--html",
        action="store_true",
        help="Tambem gera versao HTML (requer pacote 'markdown').",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        content = load_template(args.template)
    except FileNotFoundError as exc:
        print(str(exc))
        return 1

    stats = validate_content(content)
    write_markdown(content, args.output)

    print(f"[OK] Markdown gerado: {args.output.resolve()}")
    print(
        f"[INFO] Paginas: {stats['pages']} | Imagens: {stats['images']} | "
        f"Diagramas: {stats['diagrams']} | Checklists: {stats['checklists']}"
    )

    if args.html:
        html_path = args.output.with_suffix(".html")
        rendered = write_html(content, html_path)
        if rendered:
            print(f"[OK] HTML gerado: {html_path.resolve()}")
        else:
            print(
                "[WARN] Pacote 'markdown' nao instalado. "
                "Execute: pip install markdown"
            )

    return 0


if __name__ == "__main__":
    sys.exit(main())
