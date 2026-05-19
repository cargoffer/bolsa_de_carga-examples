"""
Bolsa de Carga Python Client
Production-ready SDK for Cargoffer Bolsa de Carga API
"""

import requests
from typing import Optional, Dict, List, Any


class BolsaDeCargaClient:
    def __init__(self, api_key: str, base_url: str = "https://api.cargoffer.com"):
        self.api_key = api_key
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        })
    
    # === AUCTIONS ===
    
    def list_active_auctions(self, limit: int = 50) -> List[Dict]:
        """Get all active auctions"""
        response = self.session.get(
            f"{self.base_url}/auction/active",
            params={"limit": limit}
        )
        response.raise_for_status()
        return response.json()
    
    def get_auction(self, service_code: str) -> Dict:
        """Get auction details by service code"""
        response = self.session.get(
            f"{self.base_url}/auction/{service_code}"
        )
        response.raise_for_status()
        return response.json()
    
    def create_auction(self, auction_data: Dict) -> Dict:
        """Create a new auction"""
        response = self.session.post(
            f"{self.base_url}/auction/",
            json=auction_data
        )
        response.raise_for_status()
        return response.json()
    
    def update_auction(self, service_code: str, data: Dict) -> Dict:
        """Update existing auction"""
        response = self.session.put(
            f"{self.base_url}/auction/{service_code}",
            json=data
        )
        response.raise_for_status()
        return response.json()
    
    def delete_auction(self, service_code: str) -> Dict:
        """Delete auction"""
        response = self.session.delete(
            f"{self.base_url}/auction/{service_code}"
        )
        response.raise_for_status()
        return response.json()
    
    def publish_auction(self, service_code: str) -> Dict:
        """Publish auction to marketplace"""
        response = self.session.put(
            f"{self.base_url}/auction/publish/{service_code}"
        )
        response.raise_for_status()
        return response.json()
    
    def accept_bid(self, service_code: str) -> Dict:
        """Accept current bid and close auction"""
        response = self.session.put(
            f"{self.base_url}/auction/acceptCurrent/{service_code}"
        )
        response.raise_for_status()
        return response.json()
    
    def sign_auction(self, service_code: str, signature_data: Dict) -> Dict:
        """Sign auction with CMR data"""
        response = self.session.put(
            f"{self.base_url}/auction/sign/{service_code}",
            json=signature_data
        )
        response.raise_for_status()
        return response.json()
    
    # === ADDRESSES ===
    
    def list_addresses(self, limit: int = 50) -> List[Dict]:
        """List addresses"""
        response = self.session.get(
            f"{self.base_url}/api/address/",
            params={"limit": limit}
        )
        response.raise_for_status()
        return response.json()
    
    def create_address(self, address_data: Dict) -> Dict:
        """Create address"""
        response = self.session.post(
            f"{self.base_url}/api/address/",
            json=address_data
        )
        response.raise_for_status()
        return response.json()
    
    # === TRUCKERS ===
    
    def list_truckers(self, limit: int = 50) -> List[Dict]:
        """List truckers"""
        response = self.session.get(
            f"{self.base_url}/api/truckers/",
            params={"limit": limit}
        )
        response.raise_for_status()
        return response.json()
    
    # === VEHICLES ===
    
    def list_vehicles(self, limit: int = 50) -> List[Dict]:
        """List vehicles"""
        response = self.session.get(
            f"{self.base_url}/api/vehicle/",
            params={"limit": limit}
        )
        response.raise_for_status()
        return response.json()
    
    def create_vehicle(self, vehicle_data: Dict) -> Dict:
        """Create vehicle"""
        response = self.session.post(
            f"{self.base_url}/api/vehicle/",
            json=vehicle_data
        )
        response.raise_for_status()
        return response.json()


# Usage example
if __name__ == "__main__":
    client = BolsaDeCargaClient("your-api-key")
    
    # List active auctions
    auctions = client.list_active_auctions()
    print(f"Active auctions: {len(auctions)}")
    
    # Create auction
    auction = client.create_auction({
        "from": {
            "city": "Madrid",
            "postal_code": "28001",
            "country": "ES"
        },
        "to": {
            "city": "Barcelona", 
            "postal_code": "08001",
            "country": "ES"
        },
        "goods": {
            "description": "General cargo",
            "weight": 1000,
            "packages": 10
        },
        "vehicle_type": "rigid",
        "pickup_date": "2026-06-01"
    })
    print(f"Created: {auction.get('serviceCode')}")