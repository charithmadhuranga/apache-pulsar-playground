#!/bin/bash

echo "🚀 Initializing Pulsar Environment..."

# Ensure containers are running
docker-compose up -d

echo "⏳ Waiting for Pulsar Admin API..."
until curl -s http://localhost:8080/admin/v2/clusters > /dev/null; do
  printf "."
  sleep 2
done

echo -e "\n✅ Pulsar is ready. Configuring Tenants and Topics..."

# Execute the Python logic to define the topology
python3 scripts/create_topics.py

echo "🎉 Setup complete."