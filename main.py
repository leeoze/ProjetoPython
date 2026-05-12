from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Inicializando aplicação
app = FastAPI()

# Lista para armazenar tarefas
tarefas = []

# Modelo da tarefa
class Tarefa(BaseModel):
    nome: str
    descricao: str

# Rota inicial
@app.get("/")
def home():
    return {"mensagem": "API de tarefas funcionando!"}

# Adicionar tarefa
@app.post("/tarefas")
def adicionar_tarefa(tarefa: Tarefa):
    nova_tarefa = {
        "nome": tarefa.nome,
        "descricao": tarefa.descricao,
        "concluida": False
    }

    tarefas.append(nova_tarefa)

    return {
        "mensagem": "Tarefa adicionada com sucesso!",
        "tarefa": nova_tarefa
    }

# Listar tarefas
@app.get("/tarefas")
def listar_tarefas():
    return tarefas

# Marcar tarefa como concluída
@app.put("/tarefas/{nome}")
def concluir_tarefa(nome: str):

    for tarefa in tarefas:
        if tarefa["nome"] == nome:
            tarefa["concluida"] = True

            return {
                "mensagem": "Tarefa concluída!",
                "tarefa": tarefa
            }

    raise HTTPException(
        status_code=404,
        detail="Tarefa não encontrada"
    )

# Remover tarefa
@app.delete("/tarefas/{nome}")
def remover_tarefa(nome: str):

    for tarefa in tarefas:
        if tarefa["nome"] == nome:
            tarefas.remove(tarefa)

            return {
                "mensagem": "Tarefa removida com sucesso!"
            }

    raise HTTPException(
        status_code=404,
        detail="Tarefa não encontrada"
    )