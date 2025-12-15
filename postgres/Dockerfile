FROM postgres:16-alpine

# Set environment variables
ENV POSTGRES_DB=penny_db
ENV POSTGRES_USER=penny_user
ENV POSTGRES_PASSWORD=penny_pass

# Copy initialization script
COPY init.sql /docker-entrypoint-initdb.d/

# Expose PostgreSQL port
EXPOSE 5432
