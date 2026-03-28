# FastAPI + MongoDB Boilerplate

This is a FastAPI boilerplate, which includes includes:

- MongoDB as database
- Bcrypt for password hashing
- JWT for user token management and verification
- Dockerfile and docker-compose files for easy deployment
- CORS Middleware configuration

## 📚 Features

1. User registration.
2. User authentication and token creation.
3. User verification and token validation.
4. Encrypted password management.

## 🚀 Quick Start

You'll need Docker and Docker Compose to run this application.

1. Build the project

```bash
docker-compose build
```

2. Start the project

```bash
docker-compose up -d
```

3. Watch logs

```bash
docker-compose logs -f app
```

This command will start the FastAPI
777777777777 server on port 8000, the MongoDB service on port 27017 and Mongo admin panel on port 8081.
You can navigate to `http://localhost:8000/docs` in your browser to access the automatically generated API documentation.

## 📚 Project Structure

The main sections of the project are:


## ⚙️ Local Development

```
poetry install
poetry shell
sh ./scripts/launch.sh
```
