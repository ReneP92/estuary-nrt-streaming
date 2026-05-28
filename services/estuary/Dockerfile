FROM python:3.11-slim

RUN apt-get update \
  && apt-get install -y --no-install-recommends ca-certificates curl bash \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install flowctl
RUN curl -fsSL https://github.com/estuary/flow/releases/latest/download/flowctl-linux-amd64 -o /usr/local/bin/flowctl \
  && chmod +x /usr/local/bin/flowctl

COPY bootstrap.sh /app/bootstrap.sh
COPY flow /app/flow

RUN chmod +x /app/bootstrap.sh

CMD ["/app/bootstrap.sh"]
