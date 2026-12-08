# Official Jenkins image (LTS version, Java 21)
FROM jenkins/jenkins:lts-jdk21

# Administrator permissions for system installations
USER root

# 1. Install Python and curl
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        ca-certificates curl python3 python3-venv python3-pip \
    && rm -rf /var/lib/apt/lists/*

# 2. Install the Docker client
RUN install -m 0755 -d /etc/apt/keyrings \
    && curl -fsSL https://download.docker.com/linux/debian/gpg \
        -o /etc/apt/keyrings/docker.asc \
    && chmod a+r /etc/apt/keyrings/docker.asc \
    && . /etc/os-release \
    && ARCH=$(dpkg --print-architecture) \
    && echo "deb [arch=$ARCH signed-by=/etc/apt/keyrings/docker.asc]" \
        "https://download.docker.com/linux/debian $VERSION_CODENAME stable" \
        > /etc/apt/sources.list.d/docker.list \
    && apt-get update \
    && apt-get install -y --no-install-recommends docker-ce-cli \
    && rm -rf /var/lib/apt/lists/*

# 3. Install Jenkins plugins
COPY plugins.txt /usr/share/jenkins/ref/plugins.txt

RUN jenkins-plugin-cli --plugin-file /usr/share/jenkins/ref/plugins.txt

USER jenkins