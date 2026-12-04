Project Name: Gig Tracker
Project Description: A python powered app to help freelance workers track gig appications
**Project Setup in Progress**

1. Prerequisites
Docker and Docker Compose installed
Git installed

2.  Clone and set up .env file:
git clone https://github.com/mdb1710/gig-tracker-app.git
cd gig_tracker

cp .env.example .env
edit and fill in JWT_SECRET_KEY, APP_ENV, and DATABASE_URL from docker-compose.yml

3. Build and run Docker Compose
docker compose up --build
API will be available at https://localhost:8000(host) → web container port 5000

4. Run database in the container
docker compose exec web flask db upgrade

5.  Verification (curl used here but can also use postman)
to Register user
curl -X POST http://localhost:8000/register \
  -H "Content-Type: application/json" \
  -d '{"username": "test_user", "password": "TestPass123"}'
to Login user
curl -X POST http://localhost:8000/login \
  -H "Content-Type: application/json" \
  -d '{"username": "test_user", "password": "TestPass123"}'
to Create a Test gig
curl -X POST http://localhost:8000/gigs \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_HERE" \
  -d '{
    "title": "Test Gig",
    "description": "Testing Docker Compose setup",
    "rate": 100,
    "gig_type": "fixed",
    "status": "open"
  }'
to list gigs:
curl -X GET http://localhost:8000/gigs \
  -H "Authorization: Bearer YOUR_JWT_HERE"

6. Shutdown and Restart (Persistance check)
docker compose down
docker compose up
curl -X GET http://localhost:8000/gigs \
  -H "Authorization: Bearer YOUR_JWT_HERE"

Environment Variables
- JWT_SECRET_KEY (token for user JWTs - e.g. key-to-login) 
- DATABASE_URL (URl for the existing live database - e.g. sqlite:///example.db)
- APP_ENV (type of environment configuration - development, testing, production)

Database / Migrations
- No Migrations Currently