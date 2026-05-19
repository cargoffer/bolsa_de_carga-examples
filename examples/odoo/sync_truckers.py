"""
Odoo Integration - Sync Truckers with Odoo Contacts
"""
import xmlrpc.client as xmlrpclib
import requests


class TruckerSyncer:
    def __init__(self, bolsa_api_key, odoo_url="http://odoo:8069/xmlrpc/",
                 odoo_db="prod", odoo_user="admin", odoo_pass="password"):
        self.bolsa_api_key = bolsa_api_key
        self.odoo_url = odoo_url
        self.odoo_db = odoo_db
        self.odoo_user = odoo_user
        self.odoo_pass = odoo_pass
        
        # Connect to Odoo
        self.odoo = xmlrpclib.ServerProxy(f"{odoo_url}/common")
        self.uid = self.odoo.login(odoo_db, odoo_user, odoo_pass)
        self.models = xmlrpclib.ServerProxy(f"{odoo_url}/object")
    
    def sync_all(self):
        """Sync all truckers from Odoo to Bolsa de Carga"""
        # Get Odoo contacts with trucker category
        contacts = self.models.execute_kw(
            self.odoo_db, self.uid, self.odoo_pass,
            'res.partner', 'search_read',
            [[['category_id.name', '=', 'Trucker']]],
            {'fields': ['name', 'email', 'phone', 'street', 'city']}
        )
        
        synced = 0
        headers = {"Authorization": f"Bearer {self.bolsa_api_key}"}
        
        for contact in contacts:
            trucker_data = {
                "name": contact['name'],
                "email": contact.get('email'),
                "phone": contact.get('phone'),
                "license": "pending",  # Would need additional field
            }
            
            response = requests.post(
                "https://api.cargoffer.com/api/truckers/",
                json=trucker_data,
                headers=headers
            )
            
            if response.status_code in [200, 201]:
                synced += 1
        
        return {"synced": synced, "total": len(contacts)}


if __name__ == "__main__":
    syncer = TruckerSyncer(
        "YOUR_API_KEY",
        odoo_url="http://odoo:8069/xmlrpc/",
        odoo_db="prod",
        odoo_user="admin",
        odoo_pass="password"
    )
    
    result = syncer.sync_all()
    print(f"Synced {result['synced']}/{result['total']} truckers")