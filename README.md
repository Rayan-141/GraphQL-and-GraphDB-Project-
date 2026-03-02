# Delivery Package Tracking System - GraphQL API

A professional, modular GraphQL API built with **Python**, **FastAPI**, and **MongoDB** for managing and tracking delivery packages in real-time.

## 🚀 Project Overview
This system solves the problem of package traceability. It allows for the creation of shipments, automated tracking number generation, and persistent logging of every status update at various hubs.

### Key Features:
- **Persistent Storage**: Integrated with MongoDB for real-time data persistence.
- **Relational Data**: Seamlessly link Senders, Recipients, and Packages.
- **Tracking History**: Full audit trail of every location the package visits.
- **Flexible API**: GraphQL allows clients to request only the specific data they need.

---

## 🏗️ Modular File Structure
The project is organized into dedicated modules for better maintainability:

| File | Purpose |
| :--- | :--- |
| **`main.py`** | Entry point of the application. Mounts the GraphQL interface. |
| **`db.py`** | Handles MongoDB connection and initial data seeding. |
| **`models.py`** | Defines GraphQL Object Types (Package, Sender, Recipient, etc.). |
| **`schemas.py`** | The "Brain" - contains all Queries and Mutations logic. |
| **`requirements.txt`** | List of all Python dependencies. |
| **`postman_collection.json`** | Pre-configured API testing suite for Postman. |

---

## 🛠️ Installation & Setup

### 1. Requirements
- Python 3.10+
- MongoDB (Running locally on `localhost:27017`)

### 2. Setup Commands
```bash
# Install dependencies
python3 -m pip install -r requirements.txt

# Start the server
python3 -m uvicorn main:app --reload
```

---

## 📸 Documentation Guide (Where to take Screenshots)

To make your documentation look professional, take screenshots at these stages:

### **Screenshot 1: The Server Running**
- **Action**: Run the `uvicorn` command in your terminal.
- **What to Capture**: The terminal window showing "Uvicorn running on http://127.0.0.1:8000".

### **Screenshot 2: Creating a Shipment**
- **Interface**: [http://127.0.0.1:8000/graphql/](http://127.0.0.1:8000/graphql/)
- **Code to Paste**:
  ```graphql
  mutation {
    createShipment(input: {
      senderId: 1
      recipientId: 1
      weight: 5.0
      dimensions: "12x12x12"
    }) {
      package {
        trackingNumber
        status
      }
    }
  }
  ```
- **What to Capture**: The GraphiQL window with the code on the left and the success JSON on the right.

### **Screenshot 3: Tracking a Package**
- **Code to Paste**:
  ```graphql
  query {
    package(trackingNumber: "TRX10000x") {
      trackingNumber
      status
      sender { name }
      recipient { name }
      trackingUpdates {
        location
        status
        timestamp
      }
    }
  }
  ```
- **What to Capture**: The result showing the full package details retrieved from MongoDB.

### **Screenshot 4: Postman Verification**
- **Action**: Import `postman_collection.json` and click "Send" on the "Get Recipient Packages" request.
- **What to Capture**: The Postman window showing the `200 OK` status and the JSON response.

---

## 🧪 Testing with Postman
1. Open Postman and click **Import**.
2. Select the `postman_collection.json` file.
3. Test the **Mutations** first to add data, then use **Queries** to fetch it.

---

## 📦 Tech Stack
- **Framework**: FastAPI (Asynchronous Python)
- **API Standard**: GraphQL (via Graphene)
- **Database**: MongoDB (via PyMongo)
- **Interface**: Starlette-Graphene (GraphiQL)
