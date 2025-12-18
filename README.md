patri-tech/
│── core/
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   ├── admin.py
│   └── migrations/
│
│── projeto/
│   ├── settings.py
│   └── urls.py
│
│── db.sqlite3
│── README.md
│── manage.py

🗄️ Modelos Implementados
✅ Unidade

Campos: id, nome, endereco

✅ Sala

Campos: id, nome, unidade (FK)

✅ Status

Campos: id, nome, descricao

✅ Categoria

Campos: id, nome

✅ Bem

Campos:
id, nome, tombo (único), unidade (FK), sala (FK), status (FK), categoria (FK), timestamps

🔗 Endpoints da API
📌 Unidades
Método	Rota	Descrição
GET	/api/unidades/	Lista unidades
POST	/api/unidades/	Cria unidade
📌 Salas
Método	Rota	Descrição
GET	/api/salas/	Lista salas
POST	/api/salas/	Cria sala
📌 Status
Método	Rota	Descrição
GET	/api/status/	Lista status
POST	/api/status/	Cria status
📌 Categorias
Método	Rota
GET	/api/categorias/
POST	/api/categorias/
GET	/api/categorias/{id}/
PUT/PATCH	/api/categorias/{id}/
DELETE	/api/categorias/{id}/
📌 Bens
Método	Rota
GET	/api/bens/
POST	/api/bens/
GET	/api/bens/{id}/
PUT/PATCH	/api/bens/{id}/
DELETE	/api/bens/{id}/
🧾 Documentação Swagger

Acesse em:

👉 http://127.0.0.1:8000/docs/

JSON da documentação:

👉 http://127.0.0.1:8000/schema/

🔧 Como Rodar o Projeto
1️⃣ Criar e ativar o ambiente virtual
python -m venv venv
source venv/Scripts/activate

2️⃣ Instalar dependências
pip install -r requirements.txt

3️⃣ Migrar banco de dados
python manage.py migrate

4️⃣ Rodar servidor
python manage.py runserver

🔐 Acesso ao Admin

👉 http://127.0.0.1:8000/admin

Criar superusuário:

python manage.py createsuperuser

📌 Repositório Oficial

🔗 https://github.com/zetgsche-25/Estudo-dirigido-008