Basic Container Lifecycle
# Pull image from Docker Hub
docker pull dockerlrnz1/website-launch:v1  

# Run container in detached mode (-d), map port 80
docker run -d -p 80:80 dockerlrnz1/website-launch:v1  

# List running containers
docker ps  

# Stop a container
docker stop <container_id>  

# Start a stopped container
docker start <container_id>  

# Remove a container
docker rm <container_id>  

# Remove an image
docker rmi dockerlrnz1/website-launch:v1  

🔹 Logs & Debugging
# View logs of a container
docker logs <container_id>  

# Follow logs in real time
docker logs -f <container_id>  

# Check exposed ports of an image
docker inspect <image_name> | grep -i ExposedPorts  

# Exec into running container (get a shell inside)
docker exec -it <container_id> bash  

🔹 System & Cleanup
# List all containers (running + stopped)
docker ps -a  

# List all images
docker images  

# Remove unused containers, images, networks, cache
docker system prune -f  

# Check Docker version
docker --version  