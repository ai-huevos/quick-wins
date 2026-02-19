Based on the documentation provided, the API from Sintic Bolivia handles computerized invoicing (Facturación Computarizada), not SEAD factoring processes. The API is designed for invoice generation and management in Bolivia according to tax authority regulations. Here are all the available endpoints and routes:
API Endpoints - Facturación Computarizada Bolivia
Authentication
POST  /api/v1.0.0/users/get-token/  
Obtains a JWT token required for all subsequent requests. Include the token in headers as  Authorization: Bearer token  
Invoice Operations
POST  /api/invoices/  
Creates a new invoice with customer details, items, and totals 
GET  /api/invoices/  
Retrieves a list of invoices with optional filters (date range and status) 
GET  /api/invoices/invoice_id/qr  
Returns the QR code for a specific invoice as a base64-encoded PNG image 
GET  /api/invoices/invoice_id/pdf  
Returns the PDF document for a specific invoice as a base64-encoded buffer 
GET  /api/invoices/invoice_id/void  
Voids/cancels a previously issued invoice 
Key Parameters
The invoice creation endpoint requires the following fields: customer name, NIT/RUC/NIF (tax ID), subtotal, total, invoice date/time, currency code (BOB), and an array of items with product codes, names, prices, quantities, and totals 
Query parameters for listing invoices include  dfrom  (start date),  dto  (end date), and  status  (issued or void) 
Note: This API is for invoicing, not factoring. If you need SEAD factoring documentation specifically, you may need to contact the appropriate financial services provider in Bolivia, as SEAD typically refers to financial factoring/financing services, not invoice generation 

Based on the documentation, the complete route to obtain the API token (authentication key) is:
POST  https://sinticbolivia.net/api/v1.0.0/users/get-token/  
Request Details
Method: POST 
Headers:
	•	Content-Type: application/json 
Body (JSON):
{
  "username": "your_username",
  "password": "your_password"
}
Response
The API returns a JWT token that must be included in all subsequent requests 
{
  "response": "ok",
  "code": 200,
  "data": {
    "token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiJ9...",
    "user": {
      "user_id": 10000,
      "username": "demo@dominio.com",
      "first_name": "Usuario",
      "last_name": "Demo",
      ...
    }
  }
}

Using the Token
For all subsequent API calls, include the token in the Authorization header
Authorization: Bearer [your_token_here]
Important: You need to request API access through Sintic Bolivia’s contact forms to receive your credentials and assigned instance URL before you can authenticate 