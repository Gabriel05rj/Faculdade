# ⚽ SocioTorcedor

Sistema web para o **gerenciamento de sócios-torcedores de clubes de futebol**, desenvolvido em Python com o framework Django. O sistema permite cadastrar torcedores, cadastrar times e vincular cada torcedor a um time por meio de uma inscrição de sócio-torcedor.

---

## 👥 Integrantes do grupo

| Nome dos integrantes |
|------|----------------|
| _Integrante 1_ | Nathan Quintela |
| _Integrante 2_ | Gabriel Regis |
| _Integrante 3_ | Cauã Moura |
| _Integrante 4_ | João Victor de Medeiros |
| _Integrante 5_ | George Soares|

> Substitua os campos acima pelos nomes e registros dos integrantes do grupo.

---

## 📖 Sobre o projeto

O objetivo do projeto é oferecer uma base simples e organizada para controlar o programa de sócio-torcedor de times de futebol brasileiros. Com ele é possível:

- Registrar os dados pessoais dos torcedores;
- Registrar os times, com série, estado e informações sobre estádio;
- Associar um torcedor a um time (inscrição como sócio-torcedor), guardando a data da inscrição;
- Ativar ou desativar torcedores, times e inscrições sem precisar apagar registros.

A interface de gerenciamento é feita através do **Django Admin**, que permite criar, listar, editar e excluir os registros de forma prática.

---

## 🛠️ Tecnologias utilizadas

- **Python 3**
- **Django** (projeto gerado com Django 4.2.7)
- **SQLite** (banco de dados padrão do Django, arquivo `db.sqlite3`)
- **Django Admin** (interface de administração)

---

## 📁 Estrutura do projeto

```
Projeto/
├── manage.py                     # Utilitário de linha de comando do Django
├── db.sqlite3                    # Banco de dados SQLite
├── SocioTorcedor/                # Configurações do projeto
│   ├── settings.py               # Configurações gerais (apps, banco, idioma, fuso)
│   ├── urls.py                   # Rotas do projeto (admin)
│   ├── asgi.py
│   └── wsgi.py
└── Sistema/                      # Aplicação principal
    ├── admin.py                  # Registro dos modelos no Django Admin
    ├── apps.py
    ├── migrations/               # Histórico de migrações do banco
    └── models/
        ├── __init__.py
        ├── torcedor_models.py    # Modelo Torcedor
        ├── times_models.py       # Modelo Times
        └── socioTorcedor_models.py  # Modelo SocioTorcedor
```

---

## ⚙️ Funcionamento do sistema

O sistema é organizado em torno de **três entidades** principais, representadas por modelos Django na aplicação `Sistema`.

### 1. Torcedor

Armazena os dados da pessoa que deseja ser sócio-torcedor.

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `nome` | Texto (até 20) | Primeiro nome |
| `sobrenome` | Texto (até 50) | Sobrenome |
| `email` | E-mail | E-mail de contato |
| `telefone` | Texto (até 20) | Telefone de contato |
| `idade` | Texto (até 3) | Idade do torcedor |
| `endereco` | Texto (até 30) | Endereço |
| `cpf` | Texto (até 11) | CPF |
| `genero` | Escolha | Masculino, Feminino ou Prefiro não informar |
| `criacao_data` | Data e hora | Data do cadastro (preenchida automaticamente) |
| `ativo` | Booleano | Indica se o cadastro está ativo (padrão: sim) |

### 2. Times

Armazena os clubes que possuem programa de sócio-torcedor.

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `nome` | Texto (até 20) | Nome do time |
| `serie` | Escolha | Série em que o time disputa (A, B, C ou D) |
| `estado` | Escolha | Estado (UF) de origem do time |
| `estadio` | Booleano | Indica se o time possui estádio próprio |
| `rEstadio` | Texto (até 30, opcional) | Nome do estádio, caso o time possua um |
| `ativo` | Booleano | Indica se o time está ativo (padrão: sim) |

### 3. SocioTorcedor

Faz a ligação entre um torcedor e um time. É a inscrição que torna a pessoa um sócio-torcedor.

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `torcedor_id` | Chave estrangeira → Torcedor | Torcedor que está se inscrevendo |
| `time_id` | Chave estrangeira → Times | Time para o qual o torcedor se inscreve |
| `data_inscricao` | Data e hora | Data da inscrição (preenchida automaticamente) |
| `ativo` | Booleano | Indica se a inscrição está ativa (padrão: sim) |

### Relacionamentos

```
Torcedor (1) ────< (N) SocioTorcedor (N) >──── (1) Times
```

- Um **torcedor** pode ter várias inscrições de sócio-torcedor.
- Um **time** pode ter vários sócios-torcedores.
- Ao excluir um torcedor ou um time, as inscrições relacionadas também são removidas (`on_delete=CASCADE`).

### Fluxo de uso

1. O administrador acessa o painel em `/admin/` e faz login.
2. Cadastra os **times** (nome, série, estado e estádio).
3. Cadastra os **torcedores** (dados pessoais e de contato).
4. Cria uma inscrição em **Socio torcedors**, escolhendo o torcedor e o time. A data da inscrição é registrada automaticamente.
5. Consulta, edita ou desativa qualquer registro. As listagens do admin exibem as principais colunas de cada entidade.

---

## 🚀 Como executar o projeto

### Pré-requisitos

- [Python 3](https://www.python.org/downloads/) instalado
- `pip` (gerenciador de pacotes do Python)

### Passo a passo

**1. Clone o repositório e entre na pasta do projeto**

```bash
git clone <url-do-repositorio>
cd Projeto
```

**2. (Opcional) Crie e ative um ambiente virtual**

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

**3. Instale o Django**

```bash
pip install django
```

**4. Aplique as migrações do banco de dados**

```bash
python manage.py migrate
```

**5. Crie um usuário administrador**

```bash
python manage.py createsuperuser
```

**6. Inicie o servidor de desenvolvimento**

```bash
python manage.py runserver
```

**7. Acesse o sistema**

Abra o navegador em [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) e entre com o usuário criado no passo 5.

---

## 🔧 Configurações relevantes

- **Idioma:** Português do Brasil (`pt-br`)
- **Fuso horário:** `America/Sao_Paulo`
- **Banco de dados:** SQLite (`db.sqlite3`)

> ⚠️ O projeto está com `DEBUG = True` e uma `SECRET_KEY` de desenvolvimento, portanto **não está pronto para produção**.

---

## 🔮 Possíveis melhorias futuras

- Criar telas próprias (views e templates) para cadastro e consulta, sem depender do Django Admin;
- Validar CPF, e-mail e telefone;
- Impedir inscrições duplicadas do mesmo torcedor no mesmo time;
- Adicionar planos de sócio-torcedor, mensalidades e pagamentos;
- Criar testes automatizados.

---

## 📄 Licença

Projeto desenvolvido para fins acadêmicos.
