FROM ubuntu:24.04

# Prevent interactive prompts during apt install
ENV DEBIAN_FRONTEND=noninteractive
ENV LANG=C.UTF-8

# Install base dependencies
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    wget \
    curl \
    gnupg \
    postgresql-client \
    fontconfig \
    libxrender1 \
    libxext6 \
    xfonts-75dpi \
    xfonts-base \
    python3 \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

# Copy the Odoo Debian package
# The build context will be the parent directory
COPY ./odoo_19.0.20260610_all.deb /tmp/odoo.deb

# Install Odoo using apt-get to resolve dependencies automatically
RUN apt-get update && \
    apt-get install -y --no-install-recommends /tmp/odoo.deb && \
    rm -rf /var/lib/apt/lists/* && \
    rm /tmp/odoo.deb

# Odoo stores data in /var/lib/odoo
VOLUME ["/var/lib/odoo"]

# Expose Odoo services
EXPOSE 8069 8072

# Set the default config file path
ENV ODOO_RC /etc/odoo/odoo.conf

# Switch back to odoo user created by the deb package
USER odoo

# Set the entrypoint to the odoo binary
ENTRYPOINT ["/usr/bin/odoo"]
CMD ["-c", "/etc/odoo/odoo.conf"]
