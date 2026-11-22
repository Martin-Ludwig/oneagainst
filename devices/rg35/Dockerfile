FROM --platform=linux/arm64 docker.io/library/debian:bookworm
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

RUN apt-get update && apt-get install -y --no-install-recommends \
      gcc libc6-dev pkg-config wget ca-certificates \
      libdrm-dev libgbm-dev libegl1-mesa-dev libgles2-mesa-dev libsdl2-dev \
 && rm -rf /var/lib/apt/lists/*

ARG GO_VERSION=1.27.4

RUN wget -qO- https://go.dev/dl/go${GO_VERSION}.linux-arm64.tar.gz | tar -C /usr/local -xz

ENV PATH=/usr/local/go/bin:$PATH
