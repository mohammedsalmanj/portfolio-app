
#build
docker build -t portfolio:latest .
Builds using the Dockerfile in the current directory (.).

Tags the image as portfolio:multi.
#compose 

docker-compose pull      # pull the latest images defined in docker-compose.yml
docker-compose up -d     # start containers in background (detached mode)
docker-compose logs -f   # follow logs of all running services in real time
docker-compose down      # stop and remove containers, networks (keep volumes unless -v)



1) Pull image from Docker Hub
# Pull latest tag (or replace :latest with specific tag)
docker pull dockerlrnz1/portfolio-jar:latest
# show downloaded image
docker images dockerlrnz1/portfolio-jar --format "table {{.Repository}}\t{{.Tag}}\t{{.ID}}\t{{.Size}}"

2) Run container (examples)
# Run detached, map host 9090 -> container 8080, restart automatically
docker run -d --name portfolio-9090 -p 9090:8080 --restart unless-stopped dockerlrnz1/portfolio-jar:latest

# Run with a different host port (e.g., 8081)
docker run -d --name portfolio-8081 -p 8081:8080 dockerlrnz1/portfolio-jar:latest

# Run interactively (one-off) to debug startup
docker run --rm -it --name portfolio-debug dockerlrnz1/portfolio-jar:latest bash
# or to run and see stdout in foreground
docker run --name portfolio-fore dockerlrnz1/portfolio-jar:latest

3) Quick checks (is it running / ports)
# list running containers + ports
docker ps --format "table {{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}"

# confirm host port listening (on host)
ss -ltnp | grep -E ":9090|:8080|:8081" || true

# curl the app (from host)
curl -sv http://localhost:9090/ | sed -n '1,40p'
# or from outside (replace <EC2-IP>)
curl -sv http://<EC2-PUBLIC-IP>:9090/ | sed -n '1,40p'

4) Logs & realtime follow
# show last 200 lines
docker logs --tail 200 portfolio-9090

# follow logs in real time
docker logs -f portfolio-9090

# logs with timestamps
docker logs --timestamps -f portfolio-9090

5) Exec into running container (inspect files, run commands)
# get a shell (bash if available, else sh)
docker exec -it portfolio-9090 bash || docker exec -it portfolio-9090 sh

# example inside container: list app dir /app or webapps
docker exec -it portfolio-9090 bash -c "ls -lah /app || ls -lah /usr/local/tomcat/webapps || true"

# view last lines of an internal log file (adjust path as app writes logs)
docker exec -it portfolio-9090 bash -c "tail -n 200 /app/logs/*.log 2>/dev/null || tail -n 200 /usr/local/tomcat/logs/catalina.out || true"

6) Inspect image & container metadata
# inspect container details (ports, mounts, env)
docker inspect portfolio-9090 --format '{{json .Config }}' | jq .

# inspect image labels & history
docker inspect dockerlrnz1/portfolio-jar:latest
docker history dockerlrnz1/portfolio-jar:latest --no-trunc

7) Common troubleshooting scenarios & exact fixes

Image not found / pull fails

# error: not found -> check tag/name
docker pull dockerlrnz1/portfolio-jar:latest
# if private repo -> login first
docker login


Port already in use (bind error)

# error shows: port is already allocated
ss -ltnp | grep :8080      # find process using port
docker ps                   # find container using port
# fix: stop conflicting service/container and restart
sudo systemctl stop nginx   # if host nginx occupies 80/8080
docker stop <other-container> && docker rm <other-container>
# or run container on another host port: -p 9090:8080


Container exits immediately after start

# check exit code & recent logs
docker ps -a --filter "name=portfolio-9090" --format "{{.Names}}\t{{.Status}}"
docker logs portfolio-9090
# common causes: missing jar, wrong ENTRYPOINT, app crash due to config/env
# re-run interactively for debugging:
docker run --rm -it dockerlrnz1/portfolio-jar:latest bash
# or run foreground to see stdout:
docker run --name portfolio-run dockerlrnz1/portfolio-jar:latest


404 from Tomcat / app not serving '/'

# check WAR/JAR content inside container
docker exec -it portfolio-9090 bash -c "file /app/app.jar 2>/dev/null || true; jar tf /app/app.jar | sed -n '1,80p' || true"
# If it shows BOOT-INF -> it's Spring Boot executable (java -jar is correct).
# If it's a normal WAR and Tomcat returns 404 -> check /usr/local/tomcat/webapps for ROOT.war and catalina logs:
docker exec -it portfolio-9090 bash -c "ls -la /usr/local/tomcat/webapps && tail -n 200 /usr/local/tomcat/logs/catalina.out"


Missing env vars / DB connection errors

# check environment variables passed to container
docker inspect portfolio-9090 --format '{{range .Config.Env}}{{println .}}{{end}}'

# if DB credentials missing, stop container and restart with -e VAR=val
docker run -d -e SPRING_DATASOURCE_URL="jdbc:mysql://db:3306/db" -e SPRING_DATASOURCE_USERNAME=... --name portfolio-9090 -p 9090:8080 dockerlrnz1/portfolio-jar:latest


Disk full / permission errors

# check disk inside container & host
docker exec -it portfolio-9090 bash -c "df -h / || true"
df -h
# check container filesystem perms (if WAR extraction fails)
docker exec -it portfolio-9090 bash -c "ls -la /usr/local/tomcat/webapps || true"


If you changed image and want to redeploy fresh

# stop & remove old container
docker rm -f portfolio-9090

# pull latest & run fresh
docker pull dockerlrnz1/portfolio-jar:latest
docker run -d --name portfolio-9090 -p 9090:8080 dockerlrnz1/portfolio-jar:latest


Remove image to force fresh pull

docker rmi dockerlrnz1/portfolio-jar:latest
docker pull dockerlrnz1/portfolio-jar:latest

8) Helpful one-liners
# tail logs and check container status side-by-side
watch -n 2 'docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}" && echo "--- logs ---" && docker logs --tail 20 portfolio-9090 || true'

# open a temporary debug container sharing network with target container (curl internal endpoints)
docker run --rm -it --network container:portfolio-9090 curlimages/curl:8.2.1 curl -sv http://localh