import json
from pathlib import Path

from flask import Blueprint, render_template, request, redirect, url_for

bp = Blueprint("main", __name__)

DATA_PATH = Path(__file__).resolve().parent.parent / "tarefas.json"

tarefas = []
proximo_id = 1


def carregar_dados() -> None:
    global proximo_id, tarefas

    try:
        with DATA_PATH.open("r", encoding="utf-8") as f:
            dados = json.load(f)
        tarefas = list(dados.get("tarefas", []))
        proximo_id = int(dados.get("proximo_id", 1))
    except FileNotFoundError:
        pass


def salvar_dados() -> None:
    with DATA_PATH.open("w", encoding="utf-8") as f:
        json.dump({"proximo_id": proximo_id, "tarefas": tarefas}, f, ensure_ascii=False)


def adicionar_tarefa(texto: str) -> dict | None:
    """Cria e adiciona uma tarefa na lista global."""
    global proximo_id

    texto = (texto or "").strip()
    if not texto:
        return None

    tarefa = {"id": proximo_id, "texto": texto, "feito": False}
    tarefas.append(tarefa)
    proximo_id += 1
    salvar_dados()
    return tarefa


def completar_tarefa(id: int) -> bool:
    """Marca a tarefa como feita. Retorna True se achou, False se não."""
    for t in tarefas:
        if t["id"] == id:
            t["feito"] = True
            salvar_dados()
            return True
    return False


carregar_dados()


@bp.get("/")
def index():
    tarefas_classificadas = sorted(tarefas, key=lambda t: t["feito"])
    return render_template(
        "index.html", title="Minhas tarefas", tarefas=tarefas_classificadas
    )


@bp.post("/adicionar")
def adicionar():
    texto = request.form.get("texto_tarefa", "")
    adicionar_tarefa(texto)
    return redirect(url_for("main.index"))


@bp.get("/completar/<int:id>")
def completar(id: int):
    completar_tarefa(id)
    return redirect(url_for("main.index"))