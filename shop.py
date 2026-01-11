# Part 1: Setup

# Import required SQLAlchemy components
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

# Create a SQLite database engine
# The database file 'shop.db' will be created in the same directory
engine = create_engine('sqlite:///shop.db')

# Base class that all table models will inherit from
Base = declarative_base()

# Create a session to interact with the database
Session = sessionmaker(bind=engine)
session = Session()


# Part 2: Define Tables

class User(Base):
    """
    User table
    Represents customers in the shop system
    """
    __tablename__ = 'users'

    # Primary key uniquely identifies each user
    id = Column(Integer, primary_key=True)

    # User's name
    name = Column(String)

    # User's email (must be unique)
    email = Column(String, unique=True)

    # One-to-many relationship:
    # One user can have many orders
    orders = relationship("Order", back_populates="user")


class Product(Base):
    """
    Product table
    Represents items available for purchase
    """
    __tablename__ = 'products'

    # Primary key uniquely identifies each product
    id = Column(Integer, primary_key=True)

    # Product name
    name = Column(String)

    # Product price
    price = Column(Integer)

    # One-to-many relationship:
    # One product can appear in many orders
    orders = relationship("Order", back_populates="product")


class Order(Base):
    """
    Order table
    Connects users and products with a quantity
    """
    __tablename__ = 'orders'

    # Primary key for each order
    id = Column(Integer, primary_key=True)

    # Foreign key linking to the User table
    user_id = Column(Integer, ForeignKey('users.id'))

    # Foreign key linking to the Product table
    product_id = Column(Integer, ForeignKey('products.id'))

    # Number of products ordered
    quantity = Column(Integer)

    # Many-to-one relationship:
    # Each order belongs to one user
    user = relationship("User", back_populates="orders")

    # Many-to-one relationship:
    # Each order references one product
    product = relationship("Product", back_populates="orders")



# Part 3: Create Tables

# Creates all tables in the database based on the models above
Base.metadata.create_all(engine)


# Part 4: Insert Data

# Create User records
user1 = User(name="Alice", email="alice@example.com")
user2 = User(name="Bob", email="bob@example.com")

# Add users to the session
session.add_all([user1, user2])
session.commit()  # Save users to the database

# Create Product records
product1 = Product(name="Laptop", price=1000)
product2 = Product(name="Phone", price=500)
product3 = Product(name="Headphones", price=150)

# Add products to the session
session.add_all([product1, product2, product3])
session.commit()  # Save products to the database

# Create Order records
order1 = Order(user=user1, product=product1, quantity=1)
order2 = Order(user=user1, product=product3, quantity=2)
order3 = Order(user=user2, product=product2, quantity=1)
order4 = Order(user=user2, product=product3, quantity=3)

# Add orders to the session
session.add_all([order1, order2, order3, order4])
session.commit()  # Save orders to the database


# Part 5: Queries (CRUD)

# Retrieve and display all users
print("\nAll Users:")
users = session.query(User).all()
for user in users:
    print(f"ID: {user.id}, Name: {user.name}, Email: {user.email}")

# Retrieve and display all products
print("\nAll Products:")
products = session.query(Product).all()
for product in products:
    print(f"Product: {product.name}, Price: {product.price}")

# Retrieve and display all orders with related user and product information
print("\nAll Orders:")
orders = session.query(Order).all()
for order in orders:
    print(
        f"User: {order.user.name}, "
        f"Product: {order.product.name}, "
        f"Quantity: {order.quantity}"
    )


# Update Operation

# Update the price of a product
product_to_update = session.query(Product).filter_by(name="Phone").first()
product_to_update.price = 550
session.commit()

print("\nUpdated product price for Phone.")


# Delete Operation

# Delete a user by ID
user_to_delete = session.query(User).filter_by(id=2).first()
session.delete(user_to_delete)
session.commit()

print("\nUser with ID 2 has been deleted.")