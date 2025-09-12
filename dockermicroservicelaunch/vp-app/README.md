VP App - Simple SRE intro (Flask)
--------------------------------

Files:
- app/: Flask app, Dockerfile, requirements, templates
- docker-compose.yml: builds and runs the app on port 8080

Run (Windows PowerShell):
1. Ensure Docker Desktop is running.
2. Extract the ZIP to a folder, open PowerShell there.
3. Build & run:
   docker-compose up --build

Access:
- Home: http://localhost:8080/
- Health: http://localhost:8080/api/health

Stop:
   docker-compose down
