from sqlalchemy import create_engine, String, ForeignKey, Integer, Float, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session, relationship
from typing import List

engine = create_engine('sqlite:///APIProject.db')

class Base(DeclarativeBase):
    pass

session = Session(engine)

class User(Base):
    __tablename__ = 'users'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True)
    
    orders: Mapped[List['Order']] = relationship(back_populates='user')
    
class Product(Base):
    __tablename__ = 'products'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    price: Mapped[float] = mapped_column(Float, nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=True)
    
    orders: Mapped[List['Order']] = relationship(back_populates='product')

class Order(Base):
    __tablename__ = 'orders'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    product_id: Mapped[int] = mapped_column(ForeignKey('products.id'), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    total_price: Mapped[float] = mapped_column(Float, nullable=False)
    
    user: Mapped['User'] = relationship(back_populates='orders')
    product: Mapped['Product'] = relationship(back_populates='orders')

Base.metadata.create_all(engine)

# ADDING TWO USERS
# new_user = User(name='Casey Smout', email='casey@example.com')
# new_user2 = User(name='Monica Smout', email='monica@example.com')
# session.add(new_user)
# session.add(new_user2)
# session.commit()

# ADDING THREE PRODUCTS

# product_1 = Product(name='Laptop', price=999.99, description='A high performing gaming laptop')
# product_2 = Product(name='Smartphone', price=499.99, description='A latest model smartphone')
# product_3 = Product(name='Headphones', price=199.99, description='Noise-cancelling over-the-ear headphones')
# session.add_all([product_1, product_2, product_3])
# session.commit()

# ADDING FOUR ORDERS
# order_1 = Order(user_id=1, product_id=1, quantity=1, total_price=999.99)
# order_2 = Order(user_id=1, product_id=2, quantity=2, total_price=999.98)
# order_3 = Order(user_id=2, product_id=3, quantity=1, total_price=199.99)
# order_4 = Order(user_id=2, product_id=1, quantity=1, total_price=999.99)
# session.add_all([order_1, order_2, order_3, order_4])
# session.commit()

# QUERIES EXAMPLES
# users = session.execute(select(User)).scalars().all()
# for user in users:
#     print(user.name, user.email)

# products = session.execute(select(Product)).scalars().all()
# for product in products:
#     print(product.name, product.price, product.description)
    
# orders = session.execute(select(Order)).scalars().all()
# for order in orders:
#     print(order.user.name, order.product.name, order.quantity, order.total_price)

# DML UPDATE EXAMPLE (DATA MODIFICATION LANGUAGE)
# query = select(Product).where(Product.id == 2)
# product = session.execute(query).scalars().first()
# product.price = 450.00
# session.commit()

# DELETING A USER BY ID (delete orders first, then user)
# orders_query = select(Order).where(Order.user_id == 2)
# user_orders = session.execute(orders_query).scalars().all()
# for order in user_orders:
#     session.delete(order)

# user_query = select(User).where(User.id == 2)
# user_to_delete = session.execute(user_query).scalars().first()
# session.delete(user_to_delete)
# session.commit()