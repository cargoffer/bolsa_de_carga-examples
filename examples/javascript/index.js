/**
 * Bolsa de Carga JavaScript Client
 * Production-ready SDK for Cargoffer Bolsa de Carga API
 */

class BolsaDeCargaClient {
  constructor(apiKey, baseUrl = 'https://api.cargoffer.com') {
    this.apiKey = apiKey;
    this.baseUrl = baseUrl;
    this.headers = {
      'Authorization': `Bearer ${apiKey}`,
      'Content-Type': 'application/json'
    };
  }

  async _request(method, endpoint, data = null) {
    const options = {
      method,
      headers: this.headers
    };
    if (data) {
      options.body = JSON.stringify(data);
    }
    const response = await fetch(`${this.baseUrl}${endpoint}`, options);
    return response.json();
  }

  // === AUCTIONS ===

  async listActiveAuctions(limit = 50) {
    return this._request('GET', `/auction/active?limit=${limit}`);
  }

  async getAuction(serviceCode) {
    return this._request('GET', `/auction/${serviceCode}`);
  }

  async createAuction(auctionData) {
    return this._request('POST', '/auction/', auctionData);
  }

  async updateAuction(serviceCode, data) {
    return this._request('PUT', `/auction/${serviceCode}`, data);
  }

  async deleteAuction(serviceCode) {
    return this._request('DELETE', `/auction/${serviceCode}`);
  }

  async publishAuction(serviceCode) {
    return this._request('PUT', `/auction/publish/${serviceCode}`);
  }

  async acceptBid(serviceCode) {
    return this._request('PUT', `/auction/acceptCurrent/${serviceCode}`);
  }

  async signAuction(serviceCode, signatureData) {
    return this._request('PUT', `/auction/sign/${serviceCode}`, signatureData);
  }

  // === ADDRESSES ===

  async listAddresses(limit = 50) {
    return this._request('GET', `/api/address/?limit=${limit}`);
  }

  async createAddress(addressData) {
    return this._request('POST', '/api/address/', addressData);
  }

  // === TRUCKERS ===

  async listTruckers(limit = 50) {
    return this._request('GET', `/api/truckers/?limit=${limit}`);
  }

  // === VEHICLES ===

  async listVehicles(limit = 50) {
    return this._request('GET', `/api/vehicle/?limit=${limit}`);
  }

  async createVehicle(vehicleData) {
    return this._request('POST', '/api/vehicle/', vehicleData);
  }
}

// Usage example
// const client = new BolsaDeCargaClient('your-api-key');
// const auctions = await client.listActiveAuctions();
// console.log('Active auctions:', auctions.length);

module.exports = { BolsaDeCargaClient };