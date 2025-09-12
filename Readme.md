# Portfolio App 🚀

A Java-based portfolio web application built with Maven and packaged as a WAR/JAR.  
This project demonstrates a simple end-to-end workflow: building with Maven, containerizing with Docker, and running locally or in the cloud.

---

## 📂 Project Structure
- `src/main` → Java source code  
- `pom.xml` → Maven project file  
- `target/` → Compiled artifacts (`.war` / `.jar`) after build  
- `dockersite`, `dockerportfoliolaunch` → Docker-related setup and experiments  
- `ebsoutput.png` → Screenshot of Elastic Beanstalk deployment  

---

## 🛠️ Build the Project
### Using Maven (locally)
```bash
# clean and package the app (artifact will be in target/)
mvn clean package -DskipTests
🐳 Run with Docker
Build image (multi-stage, from Dockerfile)
bash
Copy code
docker build -t portfolio-app:latest .
Run container (map host port → container port 8080)
bash
Copy code
# Run on host port 9090
docker run -d --name portfolio -p 9090:8080 portfolio-app:latest

# Check logs
docker logs -f portfolio
Pull from Docker Hub
bash
Copy code
docker pull dockerlrnz1/portfolio-jar:latest
docker run -d --name portfolio-jar -p 9090:8080 dockerlrnz1/portfolio-jar:latest
⚙️ Run with Docker Compose
bash
Copy code
docker-compose pull      # fetch images
docker-compose up -d     # start services in background
docker-compose logs -f   # follow logs in real time
docker-compose down      # stop and remove containers/networks
🔍 Troubleshooting
Port already in use

bash
Copy code
docker ps
# stop or remove the container using that port
docker rm -f <container_id>
Or run on a different host port:

bash
Copy code
docker run -d -p 9091:8080 portfolio-app:latest
App shows HTTP 404

Check logs:

bash
Copy code
docker logs -f portfolio
Ensure the artifact (.jar or ROOT.war) was copied into the container.

Rebuild clean

bash
Copy code
docker system prune -a --volumes -f
docker build -t portfolio-app:latest .
Exec into container

bash
Copy code
docker exec -it portfolio bash
ls -lah /app || ls -lah /usr/local/tomcat/webapps