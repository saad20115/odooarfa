# Hostinger VPS Deployment Guide (Odoo 19 + Odoo 18)

This guide explains how to install Odoo 19 Community alongside an existing Odoo 18 installation on a Hostinger VPS without using Docker.

## 1. Create a Dedicated System User

Do not run Odoo 19 with the `root` user or the same user as Odoo 18.

```bash
sudo adduser --system --quiet --shell=/bin/bash --home=/opt/odoo19 --gecos 'ODOO19' --group odoo19
```

## 2. PostgreSQL Configuration

Create a dedicated database user for Odoo 19.

```bash
sudo su - postgres -c "createuser -s odoo19"
```

## 3. Extract and Install Odoo 19 Package

Upload `odoo_19.0.20260610_all.deb` to your VPS, then install it:

```bash
sudo apt-get update
sudo apt-get install -y ./odoo_19.0.20260610_all.deb
```

Wait! The official `.deb` package installs to `/usr/lib/python3/dist-packages/odoo` and creates an `odoo` user, which might conflict with Odoo 18 if Odoo 18 was also installed via `.deb`.

**CRITICAL WARNING:**
If Odoo 18 was installed using the `.deb` package, you **CANNOT** install Odoo 19 using the `.deb` package on the same server, because `.deb` packages overwrite the same system paths (`/usr/bin/odoo`, `/etc/odoo/odoo.conf`, `/var/lib/odoo`).

### Recommended approach (Source Install using Virtual Environment):
To run both simultaneously, install Odoo 19 from source (or extract the `.deb`) into `/opt/odoo19` and use a Python virtual environment.

```bash
# 1. Install dependencies
sudo apt-get install -y python3-venv python3-dev libxml2-dev libxslt1-dev libldap2-dev libsasl2-dev \
    libtiff5-dev libjpeg8-dev libopenjp2-7-dev zlib1g-dev libfreetype6-dev \
    liblcms2-dev libwebp-dev libharfbuzz-dev libfribidi-dev libxcb1-dev libpq-dev

# 2. Extract the .deb to get the source (since you only have the .deb)
dpkg -x odoo_19.0.20260610_all.deb /tmp/odoo19_extract
sudo mv /tmp/odoo19_extract/usr/lib/python3/dist-packages/odoo /opt/odoo19/odoo
sudo chown -R odoo19:odoo19 /opt/odoo19/odoo

# 3. Create Virtual Environment
sudo su - odoo19
cd /opt/odoo19
python3 -m venv odoo19-venv
source odoo19-venv/bin/activate

# 4. Install requirements
pip install wheel
pip install -r /opt/odoo19/odoo/requirements.txt
```

## 4. Setup Directories and Configuration

Create directories for configuration, logs, and custom addons.

```bash
# Exit from odoo19 user back to root
exit

sudo mkdir /etc/odoo19
sudo cp odoo19.conf /etc/odoo19/
sudo chown -R odoo19:odoo19 /etc/odoo19
sudo chmod 640 /etc/odoo19/odoo19.conf

sudo mkdir /var/log/odoo19
sudo chown odoo19:root /var/log/odoo19

sudo mkdir -p /opt/odoo19/custom_addons
sudo chown -R odoo19:odoo19 /opt/odoo19/custom_addons
```

## 5. Setup Systemd Service

Copy the service file and start Odoo 19.

```bash
sudo cp odoo19.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now odoo19
sudo systemctl status odoo19
```

## 6. Nginx Reverse Proxy

Copy the Nginx configuration.

```bash
sudo cp nginx_odoo19.conf /etc/nginx/sites-available/odoo19
sudo ln -s /etc/nginx/sites-available/odoo19 /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```
