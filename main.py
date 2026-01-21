from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI

# 1. INITIALISATION
app = FastAPI()
client = OpenAI(api_key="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")  # Mets ta clé ici


# 2. STRUCTURE DU MESSAGE
class UserRequest(BaseModel):
    user_input: str


# 3. LA LOGIQUE DU SECRÉTAIRE
@app.post("/assistant")
async def ask_assistant(request: UserRequest):
    phrase_utilisateur = request.user_input

    # MISSION DU SECRÉTAIRE : Organiser, corriger et structurer
    instruction_systeme = """
    Tu es un secrétaire pro de haut niveau. 
    Ta mission est d'aider le patron à organiser ses idées. 
    - Transforme les notes brouillons en listes claires.
    - Corrige l'orthographe.
    - Identifie les actions importantes (RDV, appels, tâches).
    Sois bref, poli et efficace.
    """

    # Appel à l'IA
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": instruction_systeme},
            {"role": "user", "content": phrase_utilisateur}
        ]
    )

    reponse_secretaire = completion.choices[0].message.content

    # 4. ENVOI DE LA RÉPONSE
    return {
        "status": "success",
        "data": reponse_secretaire
    }