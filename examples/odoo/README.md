# Odoo Integration Examples

This folder contains examples for integrating Cargoffer Bolsa de Carga API with Odoo.

## Prerequisites

- Odoo 14+ (Python 3.8+)
- `xmlrpc2` library for Odoo 16+

## Installation

```bash
pip install xmlrpc2 requests flask
```

## Files

| File | Description |
|------|-------------|
| `create_auction.py` | Create auction from Odoo sale order |
| `sync_truckers.py` | Sync truckers with Odoo contacts |
| `webhook_handler.py` | Handle webhooks from Cargoffer |

## Usage

### 1. Create Auction from Sale Order

```python
from create_auction import BolsaOdooClient

client = BolsaOdooClient("YOUR_API_KEY")
order = {
    "partner_id": [1, "ACME LOGISTICS SL"],
    "partner_shipping_id": [2, "Client Location"],
    "weight": 500
}
result = client.create_from_order(order)
print(f"Auction: {result['serviceCode']}")
```

### 2. Webhook Handler

```python
# Run webhook server
python webhook_handler.py

# Configure webhook URL in Cargoffer dashboard:
# https://your-server.com/webhook/bolsa
```

### 3. Sync Truckers

```python
from sync_truckers import TruckerSyncer

syncer = TruckerSyncer(
    odoo_url="http://odoo:8069/xmlrpc/",
    odoo_db="prod",
    odoo_user="admin",
    odoo_pass="password",
    bolsa_api_key="YOUR_API_KEY"
)
result = syncer.sync_all()
```