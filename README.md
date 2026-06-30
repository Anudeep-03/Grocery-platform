# 🥦 GroceryGo - Modern Grocery E-Commerce Platform

[![GitHub License](https://img.shields.io/github/license/Anudeep-03/Grocery-platform)](https://github.com/Anudeep-03/Grocery-platform/blob/main/LICENSE)
[![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)](https://www.docker.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)

GroceryGo is a high-performance, microservices-based grocery shopping platform designed for scalability, reliability, and a seamless user experience. It leverages an event-driven architecture to handle everything from product inventory and user management to order processing and invoicing.

## 🚀 Key Features

- **✨ Sleek Modern UI**: A beautiful, responsive night-themed frontend built with **Reflex**, providing a smooth full-stack experience in Python.
- **⚙️ Microservices Architecture**: Fully decoupled services ensuring high availability and independent scalability:
  - **User Service**: Profile and authentication management.
  - **Inventory Service**: Product catalog and real-time stock tracking.
  - **Order Service**: Order placement and lifecycle management.
  - **OMS (Order Management System)**: Intelligent order routing and validation.
  - **Invoice Service**: Automated billing and invoice generation.
- **⚡ Real-time Event Streaming**: Powered by **Apache Kafka** for asynchronous, reliable communication between services.
- **🗄️ Polyglot Persistence**: Optimized data storage using the right tool for the job:
  - **MongoDB**: Flexible schema for product catalogs.
  - **Redis**: Ultra-fast caching for session and performance optimization.
  - **DynamoDB**: High-scale, low-latency storage for order transactions.
- **📦 Fully Containerized**: Orchestrated with **Docker Compose** for one-command deployment.

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Frontend** | [Reflex](https://reflex.dev/) | Fullstack Python Framework |
| **Backend API** | Python, FastAPI | High-performance async APIs |
| **Message Broker** | Apache Kafka | Event-driven orchestration |
| **Primary DB** | MongoDB | Product & Inventory data |
| **Cache** | Redis | Session & State management |
| **Transaction DB** | DynamoDB | Order & Billing records |
| **DevOps** | Docker, Docker Compose | Infrastructure as Code |

## 📐 Architecture Overview

The system implements an **Event-Driven Architecture (EDA)**:
`Order Service` $\rightarrow$ `Kafka Topic` $\rightarrow$ `OMS Service` $\rightarrow$ `Kafka Topic` $\rightarrow$ `Invoice Service`

1. **User Service**: Manages user identity and authentication.
2. **Inventory Service**: Manages the "Source of Truth" for product availability.
3. **Order Service**: Captures customer intent and initiates the order pipeline.
4. **OMS**: Validates the order against current inventory and coordinates fulfillment.
5. **Invoice Service**: Finalizes the transaction by generating a legal invoice.

## 🛠️ Getting Started

### Prerequisites
- [Docker](https://www.docker.com/) & [Docker Compose](https://docs.docker.com/compose/)
- Python 3.12+ (for local development)

### Quick Start (Docker)
1. **Clone the Repository**
   ```bash
   git clone https://github.com/Anudeep-03/Grocery-platform.git
   cd Grocery-platform
   ```

2. **Launch the Entire Stack**
   ```bash
   docker-compose up -d --build
   ```

3. **Access the Platform**
   - 🌐 **Frontend**: [http://localhost:3000](http://localhost:3000)
   - 🛠️ **User Service**: [http://localhost:8001](http://localhost:8001)
   - 📦 **Inventory Service**: [http://localhost:8002](http://localhost:8002)
   - 🛒 **Order Service**: [http://localhost:8003](http://localhost:8003)

## 📁 Project Structure

```text
.
├── common/                # Shared utility clients (Kafka, Redis, Cache)
├── frontend/              # Reflex Fullstack Application
├── services/
│   ├── user-service/      # User management microservice
│   ├── inventory-service/ # Product and Stock management
│   ├── order-service/     # Order placement and orchestration
│   ├── oms-service/       # Order Management System
│   └── invoice-service/S   # Invoicing and billing
└── docker-compose.yml     # System orchestration
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the project.
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`).
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---
Developed with ❤️ by [Anudeep](https://github.com/Anudeep-03)
