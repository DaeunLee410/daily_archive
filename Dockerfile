FROM python:3.11-slim

# 필요한 패키지 설치
RUN apt-get update && apt-get install -y libpq-dev gcc

# 작업 디렉토리 설정
WORKDIR /usr/src/app

# 의존성 설치
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# 소스 코드 복사
COPY . .

# 실행 권한 부여
RUN chmod +x entrypoint.sh

# 엔트리포인트 설정
ENTRYPOINT ["/usr/src/app/entrypoint.sh"]
