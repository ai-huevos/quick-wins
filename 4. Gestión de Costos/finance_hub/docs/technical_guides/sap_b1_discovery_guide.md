# SAP Business One Service Layer Discovery Guide
**Objective**: Locate and validate "invisible" API endpoints for SAP B1 Automation.
**Target System**: SAP Business One (SQL or HANA version) via Service Layer.

## 1. The Challenge
The Service Layer is an OData-based API. Even if specific documentation is not provided ("endpoints not visible"), the standard OData protocol allows us to query the system's schema directly.

## 2. Discovery Steps

### Step A: Verify Connectivity & Login
Before looking for specific endpoints, we must establish a session.

**Endpoint Pattern**: `https://<server>:50000/b1s/v1/Login`
*(Note: Port is usually 50000 or 50001 for Service Layer)*

**Action**: Run this Curl command (replace placeholders).
```bash
curl -X POST "https://YOUR_SERVER_IP:50000/b1s/v1/Login" \
-d '{ "CompanyDB": "YOUR_COMPANY_DB", "UserName": "manager", "Password": "password" }' \
-k
```
*   `CompanyDB`: The database name (ask IT if unknown, checking Login screen).
*   `-k`: Bypasses SSL certificate warnings (common in internal SAP B1 setups).

### Step B: The "Metadata" Map
If login succeeds, we can ask SAP to list **ALL** available endpoints.

**Endpoint**: `https://.../b1s/v1/$metadata`
**Action**:
1.  This returns a massive XML file describing every Entity (Table) and Property (Field).
2.  Search this XML for keywords like `Invoice`, `Stock`, `Journal`.

### Step C: Standard Entity Mapping
SAP B1 Table Names (visible in the Desktop Client via `View > System Information`) usually map predictably to Service Layer Entities.

| Concept | SAP Table | Service Layer Endpoint |
| :--- | :--- | :--- |
| **Sales Invoice** | `OINV` | `/Invoices` |
| **Credit Note** | `ORIN` | `/CreditNotes` |
| **Journal Entry** | `OJDT` | `/JournalEntries` |
| **Item Master** | `OITM` | `/Items` |
| **Business Partner** | `OCRD` | `/BusinessPartners` |
| **Inventory Count** | `OINC` | `/InventoryCountings` |
| **Goods Receipt** | `OIGN` | `/InventoryGenEntries` |

### Step D: Testing "Invisible" Data
To see if an endpoint has data, fetch the top 1 record.

```bash
# Example: Fetch 1 Invoice
curl -X GET "https://YOUR_SERVER_IP:50000/b1s/v1/Invoices?\$top=1" \
-b "B1SESSION=YOUR_SESSION_ID; ROUTEID=.node1" \
-k
```

## 3. Python Discovery Script
Use this script to probe the server if you have the IP and Credentials.

```python
import requests
import json
import urllib3

urllib3.disable_warnings()

BASE_URL = "https://YOUR_SERVER:50000/b1s/v1"
AUTH = {"CompanyDB": "DB_NAME", "UserName": "user", "Password": "pw"}

def discover():
    # 1. Login
    try:
        res = requests.post(f"{BASE_URL}/Login", json=AUTH, verify=False)
        if res.status_code != 200:
            print(f"❌ Login Failed: {res.text}")
            return
        
        cookies = res.cookies
        print("✅ Login Success! Session established.")
        
        # 2. Probe Common Endpoints
        pk_entities = ["Invoices", "JournalEntries", "Items", "InventoryGenEntries"]
        
        print("\n🔍 Probing Common Entities:")
        for entity in pk_entities:
            # Fetch just 1 record to verify access
            r = requests.get(f"{BASE_URL}/{entity}?$top=1", cookies=cookies, verify=False)
            if r.status_code == 200:
                count = len(r.json().get('value', []))
                print(f"   🟢 /{entity} is VISIBLE. (Returned {count} records)")
            else:
                print(f"   🔴 /{entity} NOT accessible. Status: {r.status_code}")

    except Exception as e:
        print(f"System Error: {e}")

if __name__ == "__main__":
    discover()
```
