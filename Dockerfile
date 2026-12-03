FROM node:22-alpine AS client
WORKDIR /build/frontend
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ ./
COPY data/ /build/data/
RUN npm run build

FROM python:3.12-slim
WORKDIR /app
COPY backend/ ./backend/
RUN pip install --no-cache-dir ./backend
COPY --from=client /build/frontend/dist /app/client
COPY data/punjab_*.json data/vehicle_rates.json data/market_rates.json /app/data/
ENV MANDIWISE_CLIENT_DIR=/app/client MANDIWISE_DATA_DIR=/app/data
CMD ["python", "backend/serve.py"]
