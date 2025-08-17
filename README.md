# CS2 Skin Comparator (MVP)

Full-stack MVP para comparar precios de skins de CS2 usando **Skinport API**.
- **Frontend**: React (.jsx) + Vite.
- **Backend**: Flask (Python).
- **Empaquetado**: Dockerfiles por servicio y `docker-compose`.

## Requisitos
- Docker 24+ y Docker Compose.

## Ejecución con Docker
```bash
docker compose up --build
```
- Frontend: http://localhost:8080
- Backend:  http://localhost:5000/healthz

## Variables útiles
- Frontend: `VITE_API_BASE_URL` (por defecto `http://localhost:5000`).
- Backend: ver `backend/.env.example` (caché TTL, currency, CORS).

## Notas
- Este MVP consulta `https://api.skinport.com/v1/items?app_id=730&currency=USD&tradable=1` y filtra por nombre.
- Para agregar más marketplaces, implementá nuevos adapters en `backend/app/adapters/` y registralos en `services/search_service.py`.

## Sin tests
- A pedido, este bundle **no incluye** tests automatizados.
