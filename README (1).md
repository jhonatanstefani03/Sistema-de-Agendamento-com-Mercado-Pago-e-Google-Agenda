# Sistema-de-Agendamento-com-Mercado-Pago-e-Google-Agenda
# Sistema de Agendamento com Mercado Pago e Google Agenda

## 📌 Sobre o Projeto

Este projeto é um sistema de agendamento online desenvolvido em Python utilizando Flask.

O cliente escolhe uma data e horário, realiza o pagamento através do Mercado Pago e, após a confirmação automática do pagamento via Webhook, o evento é criado automaticamente no Google Agenda.

Todo o fluxo é automatizado, eliminando a necessidade de confirmação manual do agendamento.

---

## 🚀 Funcionalidades

* Cadastro de agendamento
* Geração de link de pagamento Mercado Pago
* Recebimento automático de notificações (Webhook)
* Confirmação automática do pagamento
* Criação automática de eventos no Google Agenda
* Integração com Google Calendar API
* Integração com Mercado Pago API
* Exposição local utilizando Ngrok para testes

---

## 🛠 Tecnologias Utilizadas

* Python
* Flask
* Mercado Pago SDK
* Google Calendar API
* Google Service Account
* Ngrok
* HTML
* CSS

---

## 📂 Estrutura do Projeto

```text
projeto/
│
├── app.py
├── mercado.py
├── google_calendar.py
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── credentials.json
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Fluxo do Sistema

1. Administrador preenche os dados do agendamento.
2. Sistema gera um link de pagamento Mercado Pago, e envia para o cliente.
3. Cliente realiza o pagamento.
4. Mercado Pago envia uma notificação para o Webhook.
5. O sistema verifica se o pagamento foi aprovado.
6. O evento é criado automaticamente no Google Agenda do administrador.
7. O horário fica reservado.

---

## 🔑 Configuração

### 1. Clonar o projeto

```bash
git clone https://github.com/seuusuario/seu-projeto.git
cd seu-projeto
```

### 2. Criar ambiente virtual

```bash
python -m venv venv
```

### 3. Ativar ambiente virtual

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### 4. Instalar dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar variáveis de ambiente

Criar arquivo `.env`:

```env
TOKEN_MERCADOPAGO=SEU_TOKEN
```

### 6. Configurar Google Calendar

1. Criar projeto no Google Cloud.
2. Ativar Google Calendar API.
3. Criar Service Account.
4. Baixar arquivo JSON.
5. Compartilhar a agenda com o e-mail da Service Account.

---

## 🌐 Executando o Projeto

Iniciar Flask:

```bash
python app.py
```

Iniciar Ngrok:

```bash
ngrok http 5000
```

Configurar a URL gerada pelo Ngrok como:

```python
notification_url = "https://SEU-NGROK.ngrok-free.app/webhook"
```

---

## 📸 Exemplo de Fluxo

Cliente → Pagamento Mercado Pago → Webhook → Google Agenda

---

## 🔒 Segurança

* Tokens armazenados em variáveis de ambiente.
* Credenciais da Service Account não devem ser enviadas para o GitHub.
* Utilização de Webhooks para confirmação oficial de pagamento.

---

## 📈 Possíveis Melhorias

* Painel administrativo
* Banco de dados SQLite/PostgreSQL
* Cancelamento automático
* Envio de e-mail de confirmação
* Integração com WhatsApp
* Controle de horários disponíveis
* Deploy em VPS ou Cloud

---

## 👨‍💻 Autor

Desenvolvido por Jhonatan Stefani.
