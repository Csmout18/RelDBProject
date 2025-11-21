# API Project

A simple SQLAlchemy ORM project demonstrating basic database operations with Users, Products, and Orders.

## Database Schema

- **Users**: Stores user information (id, name, email)
- **Products**: Stores product details (id, name, price, description)
- **Orders**: Links users and products (id, user_id, product_id, quantity, total_price)

## Setup

1. Install SQLAlchemy
2. Run the script to create the SQLite database
3. Uncomment sections as needed to add sample data

## Operations

### Create Data
Uncomment the sections to add sample users, products, and orders.

### Query Data
Uncomment the query sections to view all users, products, or orders.

### Update Data
Updates product prices using SQLAlchemy ORM.

### Delete Data
Deletes users and their associated orders. Orders must be deleted first due to foreign key constraints.

## Database File

The SQLite database is created as `APIProject.db` in the same directory.
