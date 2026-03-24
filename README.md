# 🚀 DevOps Platform Project

![CI](https://github.com/MeirVEY770/devops-platform-project/actions/workflows/ci.yml/badge.svg)
![Docker](https://img.shields.io/badge/docker-ready-blue)
![Kubernetes](https://img.shields.io/badge/kubernetes-deployed-blue)
![Monitoring](https://img.shields.io/badge/monitoring-prometheus%20%2B%20grafana-green)
![Python](https://img.shields.io/badge/python-3.11-blue)

## 📌 О проекте
Production-like DevOps проект, демонстрирующий полный цикл разработки, деплоя и мониторинга приложения. В проекте реализовано: контейнеризация приложения, деплой в Kubernetes, CI/CD pipeline, мониторинг через Prometheus и Grafana, кастомные метрики приложения.

## 🧰 Стек
Python (Flask), PostgreSQL, Docker, Docker Compose, Kubernetes (Minikube), GitHub Actions, Docker Hub, Prometheus, Grafana.

## 🏗 Архитектура
Пользователь обращается к сервису Kubernetes (NodePort), который направляет трафик в pod'ы Flask-приложения. Приложение взаимодействует с PostgreSQL через внутренний сервис. Метрики приложения доступны через endpoint `/metrics`, собираются Prometheus через ServiceMonitor и визуализируются в Grafana.

## 📁 Структура проекта
devops-platform-project/
├── app/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── k8s/
│   ├── app-deployment.yaml
│   ├── app-service.yaml
│   ├── postgres-deployment.yaml
│   ├── postgres-service.yaml
│   └── servicemonitor.yaml
├── .github/workflows/ci.yml
├── docker-compose.yml
└── README.md

## 🐳 Локальный запуск
docker compose up --build

Доступные endpoints:
http://localhost:3000/
http://localhost:3000/health
http://localhost:3000/db-check
http://localhost:3000/metrics

## ☸️ Деплой в Kubernetes
kubectl apply -f k8s/

Проверка:
kubectl get pods
kubectl get svc

Открытие приложения:
minikube service platform-service

## 📊 Мониторинг
Приложение экспортирует метрики через endpoint `/metrics`. Используется Prometheus для сбора метрик и Grafana для визуализации.

Запуск Prometheus:
kubectl port-forward svc/monitoring-kube-prometheus-prometheus 9090

http://localhost:9090

Примеры запросов:
http_requests_total
sum(rate(http_requests_total[1m]))

Запуск Grafana:
kubectl port-forward svc/monitoring-grafana 3001:80

http://localhost:3001

Логин: admin  
Пароль:
kubectl get secret monitoring-grafana -o jsonpath="{.data.admin-password}" | base64 --decode

## ⚙️ CI/CD
Настроен GitHub Actions pipeline, который выполняет сборку Docker image и публикацию в Docker Hub.

Docker образ:
elik770/devops-platform-app

## 🔥 Реализовано
Контейнеризация приложения, multi-service архитектура, интеграция с PostgreSQL, деплой в Kubernetes, взаимодействие сервисов внутри кластера, rolling updates, публикация Docker-образов, кастомные метрики приложения, интеграция с Prometheus и Grafana, настройка ServiceMonitor, диагностика проблем деплоя (ImagePullBackOff, rollout, scraping targets).

## 🎯 DevOps практики
Docker build и push, Docker Compose, Kubernetes Deployment и Service, работа с environment variables, отладка Kubernetes, мониторинг и observability, работа с Prometheus и Grafana.

## 🚀 Дальнейшее развитие
Terraform (Infrastructure as Code), Ingress и домен, Kubernetes Secrets, Persistent Volume для PostgreSQL, автоматический деплой в Kubernetes через CI/CD, настройка alerting.

## 📌 Автор
DevOps Engineer (Junior), Москва
