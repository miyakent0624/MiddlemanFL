
# Telebridge + OpenAI Builder (Starter)

Minimal Telegram bot with plugin autoloader and an OpenAI-powered builder.

## Quickstart (Mac)

```bash
unzip telebridge-openai-starter.zip -d telebridge && cd telebridge
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

export TELEGRAM_BOT_TOKEN="123456:abc..."
export OPENAI_API_KEY="sk-..."
export OPENAI_MODEL="gpt-4o-mini"

python telebridge.py
# Telegram: /version /health /hello /ping
```

### Generate a plugin
```bash
cat > spec.txt << 'EOF'
Create plugins/echo.py with /echo that repeats the rest of the message.
EOF
python scripts/ai_build.py spec.txt
python telebridge.py
```

## Deploy to VPS
```bash
rsync -av --delete ./ middleman@YOUR_VPS_IP:/srv/telebridge/
ssh middleman@YOUR_VPS_IP
cd /srv/telebridge && python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

sudo cp ops/telebridge.service.example /etc/systemd/system/telebridge.service
sudo tee /etc/telebridge.env >/dev/null << 'EOF'
TELEGRAM_BOT_TOKEN=123456:abc...
OWNER_ID=123456789
TELEBRIDGE_VERSION=2025-09-01
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini
EOF
sudo chmod 600 /etc/telebridge.env
sudo systemctl daemon-reload
sudo systemctl enable --now telebridge.service
```
