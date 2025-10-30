Como instalar:



extrair a pasta 'ticketing'

cd ticketing

python -m venv venv

\# Linux: source venv/bin/activate  

\# Windws: venv\\Scripts\\activate

pip install -r requirements.txt

python manage.py migrate

python manage.py createsuperuser

python manage.py runserver



Endpoints disponíveis:



Método	URL				Descrição				Necessário token?

POST	/token/				Obter access e refresh token JWT	Não

POST	/token/refresh/			Atualizar token				Não

GET	/clients/			Listar clientes				Sim

POST	/clients/			Criar clientes				Sim / Admin

GET	/events/			Listar eventos				Sim

POST	/events/			Criar eventos				Sim / Admin

GET	/tickets/			Listar tickets				Sim

POST	/tickets/			Criar tickets				Sim

GET	/notifications/			Listar notificações			Sim

POST	/notifications/<id>/read/	Marcar notificação como lida	Sim



No Insomnia:



Fazer um POST com /token/ para retornar token 'access' e utilizá-lo no header de outra requisição POST com endpoint /clients/ passando um JSON:



{

&nbsp; "username": "joao",

&nbsp; "password": "senha123",

&nbsp; "email": "joao@example.com"

}



e também o token 'access' dentro de um header com key 'Authorization' e value 'Bearer <accesss\_token\_aqui>'

