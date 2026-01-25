from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os



app = FastAPI()

# Cette ligne va chercher la clé que tu as mise dans l'onglet Environment de Render
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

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