from fastapi import FastAPI, HTTPException
from db import get_connection

app = FastAPI(title="Hotel Pets API")

@app.get("/tutores")
def listar_tutores():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT id, nome, telefone, email FROM tutores")
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

@app.get("/tutores/{tutor_id}")
def consultar_tutor(tutor_id: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT id, nome, telefone, email FROM tutores WHERE id = %s",
            (tutor_id,)
        )
        tutor = cursor.fetchone()
        if not tutor:
            raise HTTPException(status_code=404, detail="Tutor não encontrado")
        return tutor
    finally:
        cursor.close()
        conn.close()

@app.get("/pets")
def listar_pets():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT id, nome, especie, raca, idade, tutor_id FROM pets")
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()

@app.get("/pets/{pet_id}")
def consultar_pet(pet_id: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(
            "SELECT id, nome, especie, raca, idade, tutor_id FROM pets WHERE id = %s",
            (pet_id,)
        )
        pet = cursor.fetchone()
        if not pet:
            raise HTTPException(status_code=404, detail="Pet não encontrado")
        return pet
    finally:
        cursor.close()
        conn.close()