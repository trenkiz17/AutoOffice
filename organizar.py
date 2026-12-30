"""Cria cópias por extensão em nova pasta, sem alterar a origem."""

import argparse
import json
import re
import shutil
from pathlib import Path


def organize(source, target, apply=False):
    source, target = Path(source).resolve(), Path(target).resolve()
    if not source.is_dir() or target.exists() or source in target.parents:
        raise ValueError("Escolha uma origem existente e uma pasta nova fora dela.")
    plan = []
    for file in sorted(source.iterdir()):
        if file.is_symlink() or not file.is_file() or file.name.startswith("."):
            continue
        ext = file.suffix[1:].lower()
        folder = "tipo_" + ext if re.fullmatch("[a-z0-9]{1,12}", ext) else "outros"
        plan.append((file, target / folder / file.name))
    report = {src.name: str(dest.relative_to(target)) for src, dest in plan}
    if apply:
        target.mkdir()
        for src, dest in plan:
            dest.parent.mkdir(exist_ok=True)
            with src.open("rb") as reader, dest.open("xb") as writer:
                shutil.copyfileobj(reader, writer)
        (target / "relatorio.json").write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding="utf8"
        )
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("origem")
    parser.add_argument("destino")
    parser.add_argument("--copiar", action="store_true")
    args = parser.parse_args()
    print(
        json.dumps(
            organize(args.origem, args.destino, args.copiar),
            indent=2,
            ensure_ascii=False,
        )
    )
