from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import db

app = FastAPI(title="Hotel Pets API", version="1.0")

class TutorCreate(BaseModel):
    nome: str
    telefone: str
    email: str

class TutorUpdate(BaseModel):
    nome: Optional[str] = None
    telefone: Optional[str] = None
    email: Optional[str] = None

class PetCreate(BaseModel):
    nome: str
    especie: str
    raca: Optional[str] = None
    idade: Optional[int] = None
    tutor_id: int

class PetUpdate(BaseModel):
    nome: Optional[str] = None
    especie: Optional[str] = None
    raca: Optional[str] = None
    idade: Optional[int] = None
    tutor_id: Optional[int] = None

@app.get("/tutores")
def listartutores():
    conexao = db.conectar()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tutores")
    resultado = cursor.fetchall()
    cursor.close()
    conexao.close()
    return resultado

@app.get("/tutores/{tutor_id}")
def consultartutor(tutor_id: int):
    conexao = db.conectar()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tutores WHERE id = %s", (tutor_id,))
    resultado = cursor.fetchone()
    cursor.close()
    conexao.close()
    if not resultado:
        raise HTTPException(status_code=404, detail="Tutor não encontrado")
    return resultado

@app.post("/tutores", status_code=201)
def criartutor(tutor: TutorCreate):
    conexao = db.conectar()
    cursor = conexao.cursor()
    sql = "INSERT INTO tutores (nome, telefone, email) VALUES (%s, %s, %s)"
    valores = (tutor.nome, tutor.telefone, tutor.email)
    cursor.execute(sql, valores)
    conexao.commit()
    novo_id = cursor.lastrowid
    cursor.close()
    conexao.close()
    return {"id": novo_id, **tutor.dict(), "mensagem": "Tutor criado com sucesso!"}

@app.put("/tutores/{tutor_id}")
def atualizatutor(tutor_id: int, tutor: TutorUpdate):
    conexao = db.conectar()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tutores WHERE id = %s", (tutor_id,))
    if not cursor.fetchone():
        cursor.close()
        conexao.close()
        raise HTTPException(status_code=404, detail="Tutor não encontrado")
    
    campos = []
    valores = []
    if tutor.nome is not None:
        campos.append("nome = %s")
        valores.append(tutor.nome)
    if tutor.telefone is not None:
        campos.append("telefone = %s")
        valores.append(tutor.telefone)
    if tutor.email is not None:
        campos.append("email = %s")
        valores.append(tutor.email)
    
    if campos:
        valores.append(tutor_id)
        sql = f"UPDATE tutores SET {', '.join(campos)} WHERE id = %s"
        cursor.execute(sql, valores)
        conexao.commit()
    
    cursor.close()
    conexao.close()
    return {"mensagem": "Tutor atualizado com sucesso!"}

@app.delete("/tutores/{tutor_id}")
def excluitutor(tutor_id: int):
    conexao = db.conectar()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM tutores WHERE id = %s", (tutor_id,))
    conexao.commit()
    if cursor.rowcount == 0:
        cursor.close()
        conexao.close()
        raise HTTPException(status_code=404, detail="Tutor não encontrado")
    cursor.close()
    conexao.close()
    return {"mensagem": "Tutor excluído com sucesso!"}

@app.get("/pets")
def listarpets():
    conexao = db.conectar()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM pets")
    resultado = cursor.fetchall()
    cursor.close()
    conexao.close()
    return resultado

@app.get("/pets/{pet_id}")
def consultarpet(pet_id: int):
    conexao = db.conectar()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM pets WHERE id = %s", (pet_id,))
    resultado = cursor.fetchone()
    cursor.close()
    conexao.close()
    if not resultado:
        raise HTTPException(status_code=404, detail="Pet não encontrado")
    return resultado

@app.post("/pets", status_code=201)
def criarpet(pet: PetCreate):
    conexao = db.conectar()
    cursor = conexao.cursor()
    
    cursor.execute("SELECT id FROM tutores WHERE id = %s", (pet.tutor_id,))
    if not cursor.fetchone():
        cursor.close()
        conexao.close()
        raise HTTPException(status_code=400, detail="O tutor informado não existe.")

    sql = "INSERT INTO pets (nome, especie, raca, idade, tutor_id) VALUES (%s, %s, %s, %s, %s)"
    valores = (pet.nome, pet.especie, pet.raca, pet.idade, pet.tutor_id)
    cursor.execute(sql, valores)
    conexao.commit()
    novo_id = cursor.lastrowid
    cursor.close()
    conexao.close()
    return {"id": novo_id, **pet.dict(), "mensagem": "Pet criado com sucesso!"}

@app.put("/pets/{pet_id}")
def atualizapet(pet_id: int, pet: PetUpdate):
    conexao = db.conectar()
    cursor = conexao.cursor(dictionary=True)
    cursor.execute("SELECT * FROM pets WHERE id = %s", (pet_id,))
    if not cursor.fetchone():
        cursor.close()
        conexao.close()
        raise HTTPException(status_code=404, detail="Pet não encontrado")
    
    campos = []
    valores = []
    if pet.nome is not None:
        campos.append("nome = %s")
        valores.append(pet.nome)
    if pet.especie is not None:
        campos.append("especie = %s")
        valores.append(pet.especie)
    if pet.raca is not None:
        campos.append("raca = %s")
        valores.append(pet.raca)
    if pet.idade is not None:
        campos.append("idade = %s")
        valores.append(pet.idade)
    if pet.tutor_id is not None:
        campos.append("tutor_id = %s")
        valores.append(pet.tutor_id)
        
    if campos:
        valores.append(pet_id)
        sql = f"UPDATE pets SET {', '.join(campos)} WHERE id = %s"
        cursor.execute(sql, valores)
        conexao.commit()
        
    cursor.close()
    conexao.close()
    return {"mensagem": "Pet atualizado com sucesso!"}

@app.delete("/pets/{pet_id}")
def excluipet(pet_id: int):
    conexao = db.conectar()
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM pets WHERE id = %s", (pet_id,))
    conexao.commit()
    if cursor.rowcount == 0:
        cursor.close()
        conexao.close()
        raise HTTPException(status_code=404, detail="Pet não encontrado")
    cursor.close()
    conexao.close()
    return {"mensagem": "Pet excluído com sucesso!"}