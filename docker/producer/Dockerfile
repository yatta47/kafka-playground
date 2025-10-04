FROM golang:1.25-alpine AS k6-builder

RUN apk add --no-cache git

# Install xk6
RUN go install go.k6.io/xk6/cmd/xk6@latest

# Build k6 with kafka extension
RUN xk6 build --with github.com/mostafa/xk6-kafka@latest

FROM python:3.11-slim

WORKDIR /app

# Install k6 from builder
COPY --from=k6-builder /go/k6 /usr/bin/k6

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy scripts
COPY producer.py .
COPY k6/ ./k6/

# Keep container running for interactive use
CMD ["tail", "-f", "/dev/null"]
