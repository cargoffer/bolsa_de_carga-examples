"""
Odoo Integration - Create Auction from Sale Order
"""
import xmlrpc.client as xmlrpclib
import requests


class BolsaOdooClient:
    def __init__(self, api_key, odoo_url="http://odoo:8069/xmlrpc/",
                 odoo_db="prod", odoo_user="admin", odoo_pass="password"):
        self.api_key = api_key
        self.odoo_url = odoo_url
        self.odoo_db = odoo_db
        self.odoo_user = odoo_user
        self.odoo_pass = odoo_pass
        
        # Connect to Odoo
        self.odoo = xmlrpclib.ServerProxy(f"{odoo_url}/common")
        self.uid = self.odoo.login(odoo_db, odoo_user, odoo_pass)
        self.models = xmlrpclib.ServerProxy(f"{odoo_url}/object")
    
    def create_from_order(self, order_id):
        """Create auction from Odoo sale order"""
        # Get order data
        order = self.models.execute_kw(
            self.odoo_db, self.uid, self.odoo_pass,
            'sale.order', 'read', [order_id],
            {'fields': ['partner_id', 'partner_shipping_id', 'order_line']}
        )
        
        if not order:
            raise ValueError(f"Order {order_id} not found")
        
        order = order[0]
        
        # Extract addresses
        partner = order['partner_id']
        shipping = order['partner_shipping_id']
        
        # Build auction data
        auction_data = {
            "from": {
                "address": partner[1],
                "city": "Madrid",  # Would need geocoding
                "postal_code": "28001",
                "country": "ES"
            },
            "to": {
                "address": shipping[1] if shipping else partner[1],
                "city": "Barcelona",
                "postal_code": "08001",
                "country": "ES"
            },
            "goods": {
                "description": "Odoo Order #{}".format(order_id),
                "weight": 500,
                "packages": 1
            },
            "vehicle_type": "rigid",
            "pickup_date": "2026-06-01"
        }
        
        # Call Bolsa de Carga API
        response = requests.post(
            "https://api.cargoffer.com/auction/",
            json=auction_data,
            headers={"Authorization": f"Bearer {self.api_key}"}
        )
        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    client = BolsaOdooClient(
        "YOUR_API_KEY",
        odoo_url="http://odoo:8069/xmlrpc/",
        odoo_db="prod",
        odoo_user="admin",
        odoo_pass="password"
    )
    
    # Create auction from order 1
    result = client.create_from_order(1)
    print(f"Auction created: {result.get('serviceCode')}")