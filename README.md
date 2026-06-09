# PythonPriceBrowser

Aplicação em Python para monitoramento de preços de produtos na Amazon. O sistema realiza consultas periódicas, registra o histórico dos preços em arquivo CSV e pode enviar notificações quando ocorrerem alterações ou quando um preço desejado for atingido.

---

## Objetivo

Automatizar o acompanhamento de preços de produtos na Amazon, permitindo:

* Consultar preços periodicamente.
* Registrar histórico de preços.
* Detectar variações de valor.
* Notificar o usuário sobre mudanças relevantes.

---

## Estrutura do Projeto

```text
PythonPriceBrowser/
│
├── src/
│   ├── Main.py
│   │
│   ├── scrapper/
│   │   └── amazonScrapper.py
│   │
│   ├── repository/
│   │   └── amazonRepository.py
│   │
│   └── notification/
│       └── amazonNotification.py
│
├── config.json
├── histórico.csv
└── README.md
```

---

## Arquitetura

O projeto segue uma separação simples de responsabilidades:

### Scrapper

Responsável por acessar a página da Amazon e extrair informações do produto.

**Arquivo:**

```text
src/scrapper/amazonScrapper.py
```

**Responsabilidades:**

* Realizar requisições HTTP.
* Ler o HTML da página.
* Extrair o preço do produto.

---

### Repository

Responsável pelo armazenamento e consulta dos dados coletados.

**Arquivo:**

```text
src/repository/amazonRepository.py
```

**Responsabilidades:**

* Salvar preços no histórico.
* Ler registros anteriores.
* Comparar valores coletados.

---

### Notification

Responsável pelo envio de notificações.

**Arquivo:**

```text
src/notification/amazonNotification.py
```

**Responsabilidades:**

* Enviar alertas por e-mail.
* Informar quedas de preço.
* Notificar quando atingir um valor alvo.

---

### Main

Ponto de entrada da aplicação.

**Arquivo:**

```text
src/Main.py
```

**Responsabilidades:**

* Inicializar os componentes.
* Executar consultas periódicas.
* Coordenar scraper, repositório e notificações.

---

## Fluxo da Aplicação

```text
Início
   │
   ▼
Consultar produto na Amazon
   │
   ▼
Extrair preço
   │
   ▼
Salvar em histórico.csv
   │
   ▼
Enviar notificação (se necessário)
   │
   ▼
Aguardar próxima execução
```

---

## Arquivos de Configuração

### config.json

Arquivo responsável pelas configurações da aplicação.

Exemplo:

```json
{
    "email": "exemplo@gmail.com",
    "senha": "aaaa aaaa aaaa aaaa"
}
```

| Campo              | Descrição                        |
| ------------------ | -------------------------------- |
| email              | Email que enviara a notificão    |
| senha              | Senha                            |

---

## Histórico de Preços

Os preços coletados são armazenados em:

```text
histórico.csv
```

Exemplo:

```csv
Data da consulta: 2026-06-08 22:37:33.744394,Preço: R$ 179.54
```

Isso permite analisar a evolução dos preços ao longo do tempo.

---

## Tecnologias Utilizadas

* Python 3.12+
* Requests
* BeautifulSoup4
* Schedule
* CSV
* JSON
* Selenium

---

## Instalação

Clone o repositório:

```bash
git clone https://github.com/seu-usuario/PythonPriceBrowser.git
```

Entre na pasta:

```bash
cd PythonPriceBrowser
```

Crie um ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente:

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

---

## Executando

```bash
python src/Main.py
```

---

## Funcionalidades Atuais

* Consulta de preços na Amazon.
* Registro de histórico em CSV.
* Leitura de configurações via JSON.
* Estrutura modular.

---

## Conceitos Praticados

* Programação Orientada a Objetos (POO)
* Web Scraping
* Manipulação de Arquivos CSV
* Manipulação de JSON
* Arquitetura em Camadas
* Agendamento de Tarefas
* Git e GitHub
* Tratamento de Exceções
