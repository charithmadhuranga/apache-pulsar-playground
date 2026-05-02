.PHONY: help setup up down produce consume clean

help:
	@echo "Pulsar Playground Commands:"
	@echo "  make setup    - Install dependencies and start cluster"
	@echo "  make up       - Start Pulsar containers"
	@echo "  make down     - Stop and remove containers"
	@echo "  make produce  - Run the Python producer"
	@echo "  make consume  - Run the Python consumer"
	@echo "  make clean    - Wipe all data and containers"

setup:
	pip install -r requirements.txt
	chmod +x setup.sh
	./setup.sh

up:
	docker-compose up -d

down:
	docker-compose down

produce:
	python3 app/producer.py

consume:
	python3 app/consumer.py

clean:
	docker-compose down -v