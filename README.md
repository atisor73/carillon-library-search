# Carillon Library Search
A searchable library of carillon compositions built with Streamlit.

## Requirements
- Python 3.12 (on Hetzner 3.10 due to ubuntu 22)
- Streamlit 1.42.0
- Pandas 2.2.3
- Altair 5.5.0

## Installation
Install dependencies:
pip install -r requirements.txt

## Run locally
streamlit run app.py

## Hosting notes
1. Streamlit community cloud
2. Hetzner server: using venv, systemd (process management), nginx (reverse proxy)

```
cd /opt/carillon-library-search
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart carillon
```

Visitor - Domain - Nginx (HTTPS) - Streamlit on port 8501 - app.py - Processed Carillon Library.csv
Preparing Hetzner server:
sudo apt update
sudo apt upgrade -y
sudo apt install -y python3.12 python3.12-venv python3-pip git nginx

Clone repo:
cd /opt
sudo git clone YOUR_GITHUB_REPOSITORY_URL carillon-library-search
sudo chown -R $USER:$USER /opt/carillon-library-search
cd /opt/carillon-library-search

Create and activate virtual environment:
python3.12 -m venv venv
source venv/bin/activate

Install dependencies:
pip install --upgrade pip
pip install -r requirements.txt

Test application:
streamlit run app.py
(Test remotely)
streamlit run app.py --server.address 0.0.0.0


Make streamlit run automatically:
sudo nano /etc/systemd/system/carillon.service
```
[Unit]
Description=Carillon Library Streamlit Application
After=network.target

[Service]
User=YOUR_USERNAME (linux username)
WorkingDirectory=/opt/carillon-library

ExecStart=/opt/carillon-library/venv/bin/streamlit run app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true

Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
```
Enable and start service: 
sudo systemctl daemon-reload
sudo systemctl enable carillon
sudo systemctl start carillon

Check if it's running:
sudo systemctl status carillon
Inspect application logs:
sudo journalctl -u carillon -f


Making changes in future run these sets of commands: 
cd /opt/carillon-library
git pull origin main
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart carillon
