# Dockerfile (multi-stage): builder -> runtime (java -jar)
# Stage 1: builder (Maven + JDK17)
FROM maven:3.9.5-eclipse-temurin-17 AS builder
WORKDIR /workspace

# make sure git is available
USER root
RUN apt-get update && apt-get install -y --no-install-recommends git ca-certificates \
 && rm -rf /var/lib/apt/lists/*

ARG GIT_REPO="https://github.com/mohammedsalmanj/portfolio-app.git"
ARG GIT_BRANCH="main"
# clone only the required branch (shallow)
RUN git clone --depth 1 --branch ${GIT_BRANCH} ${GIT_REPO} repo

WORKDIR /workspace/repo

# cache deps
RUN mvn -B dependency:go-offline

# build artifact (skip tests for speed; remove -DskipTests if you want tests)
RUN mvn -B clean package -DskipTests

# Stage 2: runtime (Java 17) — run executable jar/war with java -jar
FROM eclipse-temurin:17-jre-jammy AS runtime
WORKDIR /app

# Copy built artifact produced by builder stage into runtime as app.jar
# This assumes builder produced target/*.jar or target/*.war (Spring Boot executable)
COPY --from=builder /workspace/repo/target/*.jar /app/app.jar 2>/dev/null || \
  COPY --from=builder /workspace/repo/target/*.war /app/app.jar 2>/dev/null

EXPOSE 8080
ENTRYPOINT ["java","-jar","/app/app.jar"]
