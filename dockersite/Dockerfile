# Base image (Debian/Ubuntu family with apt)
FROM ubuntu:22.04

# Metadata
LABEL name="salman"
LABEL sitename="nanosite"
ENV DEBIAN_FRONTEND=noninteractive

# Install apache2 and cleanup apt cache to keep image small
RUN apt-get update \
 && apt-get install -y apache2 \
 && apt-get clean \
 && rm -rf /var/lib/apt/lists/*

# Copy your website files into Apache's document root
# (Place your site files in the same folder as this Dockerfile under ./www)
COPY ./www/ /var/www/html/

# Silence "Could not reliably determine the server's fully qualified domain name"
# by setting a simple ServerName. Change if you want a real domain.
RUN echo "ServerName localhost" >> /etc/apache2/apache2.conf

# Ensure apache runs in the foreground (required for container)
CMD ["/usr/sbin/apache2ctl", "-D", "FOREGROUND"]

# Expose HTTP port
EXPOSE 80
