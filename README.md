# Memórias Polaroid — Catálogo

## Backend (Django)
```
cd backend
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed              # cria categoria "Boxes" + Box Love e Box Polaroid de exemplo
python manage.py createsuperuser   # login da cliente
python manage.py runserver
```
Painel da cliente: http://localhost:8000/admin/ → **Categorias** (criar e ordenar) e **Produtos** (escolher categoria, adicionar, trocar foto/preço, ocultar)
e **Configurações do site** (número do WhatsApp, Instagram, textos).

## Frontend (Next.js)
```
cd frontend
npm install
npm run dev     # http://localhost:3000
```
Em produção, defina `NEXT_PUBLIC_API_URL` com a URL do Django, e no Django as variáveis
`DEBUG=0`, `SECRET_KEY`, `ALLOWED_HOSTS`, `CORS_ALLOWED_ORIGINS`, `CSRF_TRUSTED_ORIGINS`.
Obs.: o upload de fotos (media) precisa de disco persistente ou storage externo na hospedagem.
