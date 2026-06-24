from flask import Flask,render_template,request,redirect
from  mercado import link


app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")

@app.route('/gerar_link', methods=["POST"])
def gerador_link ():
    nome = request.form["nome"]
    telefone = request.form["telefone"]
    data = request.form["data"]
    hora = request.form["hora"]
    valor = float(request.form["valor"])

    

    link_pagamento = link(
        preco=valor,
        nome=nome,
        telefone=telefone,
        data=data,
        hora=hora
    )

    return f"""
    <h2>Link gerado com sucesso</h2>

    <input
        type="text"
        value="{link_pagamento}"
        style="width:500px"
        readonly>

    <br><br>

    <a href="{link_pagamento}" target="_blank">
        Abrir Pagamento
    </a>
    """

@app.route("/webhook", methods=["GET","POST"])
def webhook():
    from google_calendar import criar_evento
    from mercado import sdk
    dados = request.json
    
    print("Webhook recebido")
    print(dados)


    pagamento_id = dados["data"]["id"]

    pagamento = sdk.payment().get(
        pagamento_id
    )

    pagamento = pagamento["response"]

    status = pagamento["status"]

    print("Status:", status)

    if status == "approved":

        metadata = pagamento["metadata"]

        print("METADATA:")
        print(metadata)

        try:
            criar_evento(
                nome=metadata["nome"],
                telefone=metadata["telefone"],
                data=metadata["data"],
                hora=metadata["hora"]
            )

            print("Evento criado com sucesso!")

        except Exception as e:
            print("ERRO AO CRIAR EVENTO:")
            print(e)

    return "OK", 200

if __name__ == "__main__":
    app.run(debug=True)