Project Name: Gig Tracker
Project Description: A python powered app to help freelance workers track gig appications
**Project Setup in Progress**

Setup
- clone repo on machine (git clone https://github.com/mdb1710/gig-tracker-app.git)
- cd into repo folder
- create virtual environment with the command python -m venv .venv
- activate the environment with the command source .venv/bin/activate
- install dependencies in repo wiht the command pip install -r requirements.txt
- copy .env.example file and convert to .env file.
- put in environment variables into .env
- run the gig_run.py file

Environment Variables
- JWT_SECRET_KEY (token for user JWTs - e.g. key-to-login) 
- DATABASE_URL (URl for the existing live database - e.g. sqlite:///example.db)
- APP_ENV (type of environment configuration - development, testing, production)

Database / Migrations
- No Migrations Currently