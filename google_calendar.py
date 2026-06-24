from google.oauth2 import service_account
from googleapiclient.discovery import build

from datetime import datetime, timedelta

SCOPES = [
    "https://www.googleapis.com/auth/calendar"
]

SERVICE_ACCOUNT_FILE = "credentials3.json"

credentials = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE,
    scopes=SCOPES
)

service = build(
    "calendar",
    "v3",
    credentials=credentials
)

def criar_evento(
    nome,
    telefone,
    data,
    hora
):

    inicio = datetime.strptime(
    f"{data} {hora}",
    "%Y-%m-%d %H:%M"
        )

    fim = inicio + timedelta(hours=1)

    evento = {

        "summary":
            f"Bronzeamento - {nome}",

        "description":
            f"Telefone: {telefone}",

        "start": {
            "dateTime":
                inicio.isoformat(),

            "timeZone":
                "America/Sao_Paulo"
        },

        "end": {
            "dateTime":
                fim.isoformat(),

            "timeZone":
                "America/Sao_Paulo"
        }

    }

    resultado = service.events().insert(
        calendarId="jhonatanstefani03@gmail.com",
        body=evento
    ).execute()

    print(
        "Evento criado:"
    )

    print(
        resultado.get(
            "htmlLink"
        )
    )

    return resultado


