## Multi-Tenant E-Commerce Backend (Django + DRF)

This scaffold implements:
- Django project 'multi_tenant'
- App 'store' with Vendor, CustomUser, Product, Order, OrderItem
- Multi-tenant architecture (Vendor-based data separation)
- Role-based access (Store Owner / Staff / Customer)
- JWT authentication using `SimpleJWT`
- Product & Order management per tenant

---

## Setup Instructions (How to run the project)
Prerequisites
- Python 3.10+ installed
- Postman or Thunder Client (for API testing)

---
1) Open the project folder

cd multi_tenant_full_backend

2) Install dependencies

pip install -r requirements.txt

3) Apply migrations

python manage.py makemigrations OR python manage.py makemigrations store
python manage.py migrate

4) Create admin user

python manage.py createsuperuser

5) Run the development server

python manage.py runserver

---
## URLs
URL                              Purpose                    
http://127.0.0.1:8000/admin/  -  Django Admin
http://127.0.0.1:8000/api/    - API Root  

![Admin](<Multi tenant backend/Admin 0.png>)

---

## API Endpoints

Authentication
| Method | Endpoint              | Description        

| POST   | `/api/auth/register/` | Register a user (Store Owner / Staff / Customer)
| POST   | `/api/auth/login/`    | Login and get JWT tokens

![Adding Vendor](<Multi tenant backend/Add Vendor.png>)
![Adding Customer](<Multi tenant backend/Cust 2.png>)

Product APIs
| Method | Endpoint              | Description

| GET    | `/api/products/`      | List products (must be logged in)
| POST   | `/api/products/`      | Create product *(Store Owner / Staff)*
| PUT    | `/api/products/<id>/` | Update product
| DELETE | `/api/products/<id>/` | Delete product *(Store Owner only)*

Order APIs

| Method | Endpoint       | Description

| POST   | `/api/orders/` | Customer creates an order

![Test Item created by customer](<Multi tenant backend/Cust Create test item.png>)

| GET    | `/api/orders/` | View orders related to vendor

![View Order](<Multi tenant backend/View Order.png>)

---

## Multi-Tenancy Implementation

Multi-tenancy was implemented using Django model relationships.
Role-Based Access Control (RBAC)

Roles implemented:

1)Store Owner -  Manage all store data (products, orders)
2)Staff - Can manage products/orders assigned to their store
3)Customer - Can place orders only

---

Technologies Used

1)Backend - Django, Django REST Framework
2)Auth - SimpleJWT
3)Database - SQLite (development), supports PostgreSQL
4)API Testing -  Thunder Client / Postman

---

Made by **Kanishka Bhardwaj** 