#!/usr/bin/env python3
"""Confere se o repositório está limpo para publicar.

Falha (código de saída 1) se encontrar:
  - caminhos locais de máquina, nomes de empresa/projeto internos
  - padrões de chave, token ou ID de serviço
  - e-mails e telefones com cara de dado pessoal
  - marcas de material de curso (citação de módulo/aula, quadro de tarefas)
  - SKILL.md sem frontmatter YAML com name e description
  - link relativo quebrado no README.md
  - arquivo .env ou com extensão típica de segredo

Uso (na raiz do repositório):
    python scripts/validar-sanitizacao.py

Só usa a biblioteca padrão do Python 3.8+.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SELF = Path(__file__).resolve()

IGNORAR_PASTAS = {".git", "__pycache__", ".venv", "venv", "node_modules"}
EXTENSOES_TEXTO = {
    ".md", ".txt", ".py", ".js", ".ts", ".json", ".yaml", ".yml",
    ".toml", ".html", ".css", ".sh", ".ps1", ".csv", "",
}
EXTENSOES_SEGREDO = {
    ".env", ".pem", ".key", ".p12", ".pfx", ".keystore", ".jks", ".token",
}
NOMES_SEGREDO = {"credentials.json", "token.json", "client_secret.json"}

# (rótulo, regex)
PADROES = [
    ("caminho local de usuário", re.compile(r"(?i)(c:[\\/]+users[\\/]+nadia|/users/nadia)")),
    ("pasta de backup local", re.compile(r"(?i)backup\s+toshiba")),
    ("servidor local", re.compile(r"(?i)wamp64")),
    ("caminho do Dropbox", re.compile(r"(?i)dropbox[\\/]")),
    ("OneDrive local", re.compile(r"(?i)onedrive[\\/]")),
    ("nome da empresa", re.compile(r"(?i)wave[\s_-]*quantum")),
    ("nome de projeto", re.compile(r"Fil[óo]\b")),
    ("perfil interno", re.compile(r"(?i)filomarcalimprensa")),
    ("id de voz", re.compile(r"(?i)voice_id")),
    ("id de prompt", re.compile(r"pmpt_")),
    ("chave estilo sk-", re.compile(r"\bsk-[A-Za-z0-9_-]{8,}")),
    ("api_key", re.compile(r"(?i)api_key")),
    ("variável de chave", re.compile(r"OPENAI_API_KEY|ELEVEN_|AWS_SECRET")),
    ("id de vector store", re.compile(r"\bvs_[A-Za-z0-9]{10,}")),
    ("UUID", re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I)),
    ("e-mail", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("telefone", re.compile(
        r"(?<![\d.])(?:\+?55[\s-]?)?\(?\d{2}\)?[\s-]?9?\d{4}[\s-]\d{4}(?![\d.])"
    )),
    ("citação de curso (módulo/aula)", re.compile(r"(?i)m[óo]dulo\s*\d+[^\n]{0,20}aula|\[M\d+\s*[·.]\s*A\d+\]")),
    ("quadro de curso", re.compile(r"(?i)\btrello\b")),
    ("exemplo do curso", re.compile(r"(?i)exemplo\s+aplicado|exemplo\s+do\s+curso")),
]


# Exceções autorizadas: (arquivo, rótulo do padrão, título da seção onde vale).
# O padrão continua valendo em todo o resto do projeto e do próprio arquivo.
EXCECOES = {
    ("README.md", "nome de projeto", "## Exemplos reais feitos com estas skills"),
}


def secao_permitida(caminho: str, rotulo: str, secao_atual: str) -> bool:
    return any(
        caminho == arq and rotulo == rot and secao_atual == sec
        for arq, rot, sec in EXCECOES
    )


def arquivos(root: Path):
    for p in sorted(root.rglob("*")):
        if any(parte in IGNORAR_PASTAS for parte in p.relative_to(root).parts):
            continue
        if p.is_file():
            yield p


def checar_padroes(problemas: list[str]) -> int:
    lidos = 0
    for p in arquivos(ROOT):
        if p.resolve() == SELF:
            continue  # o próprio script contém os padrões
        if p.suffix.lower() not in EXTENSOES_TEXTO and p.name not in {"LICENSE", ".gitignore"}:
            continue
        try:
            texto = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            problemas.append(f"{rel(p)}: não é UTF-8 (conferir à mão)")
            continue
        lidos += 1
        caminho = rel(p)
        secao = ""
        for n, linha in enumerate(texto.splitlines(), 1):
            if linha.startswith("## "):
                secao = linha.strip()
            for rotulo, rx in PADROES:
                m = rx.search(linha)
                if m and not secao_permitida(caminho, rotulo, secao):
                    problemas.append(f"{caminho}:{n}: {rotulo}: {m.group(0)!r}")
    return lidos


def checar_segredos(problemas: list[str]) -> None:
    for p in arquivos(ROOT):
        nome = p.name.lower()
        if (
            nome == ".env"
            or nome.startswith(".env.")
            or p.suffix.lower() in EXTENSOES_SEGREDO
            or nome in NOMES_SEGREDO
            or nome.startswith("client_secret")
        ):
            problemas.append(f"{rel(p)}: arquivo com cara de segredo")


FRONTMATTER = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)


def checar_skills(problemas: list[str]) -> int:
    total = 0
    for p in sorted((ROOT / "skills").rglob("SKILL.md")):
        total += 1
        texto = p.read_text(encoding="utf-8")
        m = FRONTMATTER.match(texto)
        if not m:
            problemas.append(f"{rel(p)}: sem frontmatter YAML na primeira linha")
            continue
        campos = {}
        for linha in m.group(1).splitlines():
            if ":" in linha and not linha.startswith((" ", "\t")):
                chave, valor = linha.split(":", 1)
                campos[chave.strip()] = valor.strip().strip('"').strip("'")
        for campo in ("name", "description"):
            if not campos.get(campo):
                problemas.append(f"{rel(p)}: frontmatter sem '{campo}'")
        nome = campos.get("name", "")
        if nome and nome != p.parent.name:
            problemas.append(f"{rel(p)}: name '{nome}' diferente da pasta '{p.parent.name}'")
        if nome and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", nome):
            problemas.append(f"{rel(p)}: name '{nome}' fora do padrão minúsculas-com-hífen")
    return total


LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def checar_links_readme(problemas: list[str]) -> int:
    readme = ROOT / "README.md"
    if not readme.exists():
        problemas.append("README.md não existe")
        return 0
    total = 0
    for n, linha in enumerate(readme.read_text(encoding="utf-8").splitlines(), 1):
        for alvo in LINK.findall(linha):
            if re.match(r"^[a-z]+:", alvo) or alvo.startswith("#"):
                continue  # link externo ou âncora
            total += 1
            caminho = (ROOT / alvo.split("#", 1)[0]).resolve()
            if not caminho.exists():
                problemas.append(f"README.md:{n}: link quebrado -> {alvo}")
    return total


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    problemas: list[str] = []
    lidos = checar_padroes(problemas)
    checar_segredos(problemas)
    skills = checar_skills(problemas)
    links = checar_links_readme(problemas)

    print(f"Arquivos de texto varridos: {lidos}")
    print(f"SKILL.md conferidos: {skills}")
    print(f"Links relativos do README conferidos: {links}")
    if problemas:
        print(f"\nFALHOU: {len(problemas)} ocorrência(s)")
        for linha in problemas:
            print(f"  - {linha}")
        return 1
    print("\nPASSOU: nenhuma ocorrência encontrada.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
