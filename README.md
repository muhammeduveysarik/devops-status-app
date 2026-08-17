# DevOps Status Dashboard

Docker container içerisinde çalışan, health check desteğine sahip basit bir Flask servisi.

## Kullanılan Teknolojiler

- Python
- Flask
- Gunicorn
- Docker
- Docker Compose
- Container Health Check

## Özellikler

- Modern sistem durumu ekranı
- `/health` sağlık kontrolü endpoint'i
- Production ortamında Gunicorn sunucusu
- Docker health check
- Otomatik yeniden başlatma politikası
- Tek komutla kurulum

## Çalıştırma

```bash
docker compose up --build -d