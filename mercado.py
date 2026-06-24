from dotenv import load_dotenv
import os



load_dotenv()

ACESS_TOKEN = os.getenv(
    "TOKEN_MERCADOPAGO"
)



import mercadopago


sdk = mercadopago.SDK(
    ACESS_TOKEN
)

def link(preco:float,nome:str,telefone,data,hora):
    preference_data = { 
        "items": [
            {
                "title":"Elaine Bronze",
                "quantity": 1,
                "currency_id":"BRL",
                "unit_price": preco
            }
        ],
    "notification_url":
    "https://external-require-elevation.ngrok-free.dev/webhook",

    "metadata":{
        "nome":nome,
        "telefone":telefone,
        "data":data,
        "hora":hora
    }
        
    }

    result = sdk.preference().create(preference_data)
    payment =  result["response"]
    link_iniciar_pagamento = payment["init_point"]
    return link_iniciar_pagamento

