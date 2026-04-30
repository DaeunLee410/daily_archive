#!/bin/sh

# 데이터베이스가 준비될 때까지 대기 (선택 사항이지만 권장)
echo "Waiting for postgres..."

# 마이그레이션 및 정적 파일 수집
python manage.py migrate
python manage.py collectstatic --noinput

# gunicorn 실행 (board_project.wsgi 경로 확인!)
gunicorn board_project.wsgi:application --bind 0.0.0.0:8000
