from pydantic import BaseModel ,EmailStr
from enum import Enum
from typing import List
from datetime import datetime

from pydantic import BaseModel
from typing import List
from enum import Enum

# Enum for product categories
class Category(str, Enum):
    man = "man"
    woman = "woman"
    children = "children"

# Enum for product types
class Type(str, Enum):
    tops = "tops"
    bottoms = "bottoms"
    accessories = "accessories"

# Define the base model for a product
class ProductModel(BaseModel):
    name: str
    category: Category
    type: Type
    price: float
    description: str
    stock: int
    size: List[str]  # A list of available sizes (e.g., ["S", "M", "L"])
    color: List[str]  # A list of available colors (e.g., ["red", "blue", "black"])
    pic: str  # A URL or path to the product image

# Extend the model for a response including the ID
class ProductResponse(ProductModel):
    id: str



from pydantic import BaseModel, EmailStr
from enum import Enum

class Role(str, Enum):
    admin = "admin"
    user = "user"

# Define the base model for a user
class UserModel(BaseModel):
    username: str
    phone_number: str
    email: EmailStr
    address: str
    password: str  # Ensure this is hashed before saving in the database
    role: Role = Role.user  # Default role is 'user'

# Extend the model for a response including the ID
class UserResponse(BaseModel):
    id: str
    username: str
    phone_number: str
    email: EmailStr
    address: str
    role: Role

    class Config:
        orm_mode = True
        # Optionally exclude password in responses if it's not needed:
        # exclude = {'password'}

# Extend the model for a response including the ID
class UserResponse(UserModel):
    id: str

    class Config:
        from_attributes = True
        # You can exclude password field here for response
        # By default, password will not appear in the response

    # Optionally use a custom method to exclude password:
    # @root_validator(pre=True)
    # def exclude_password(cls, values):
    #     if 'password' in values:
    #         del values['password']
    #     return values



# Enum for order status
class OrderStatus(str, Enum):
    pending = "pending"
    shipped = "shipped"
    completed = "completed"
    cancelled = "cancelled"

# Define the base model for an order item
class OrderItem(BaseModel):
    product_id: str  # Product ID
    quantity: int  # Quantity ordered
    price: float  # Price of the product at the time of the order

# Define the base model for an order
class OrderModel(BaseModel):
    user_id: str  # User who placed the order
    items: List[OrderItem]  # List of items in the order
    total_amount: float  # Total price of the order
    status: OrderStatus = OrderStatus.pending  # Default status is 'pending'
    created_at: datetime = datetime.now()  # Time of order creation
    updated_at: datetime = datetime.now()  # Time of last update

# Extend the model for a response including the ID
class OrderResponse(OrderModel):
    id: str  # Unique identifier for the order

    class Config:
        orm_mode = True

# Example of a response for a user-specific order
class UserOrderResponse(BaseModel):
    order_id: str
    items: List[OrderItem]
    total_amount: float
    status: OrderStatus
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True



# Define the base model for a cart item
class CartItem(BaseModel):
    product_id: str  # Product ID
    quantity: int  # Quantity of the product

# Define the base model for the cart
class CartModel(BaseModel):
    user_id: str  # User who owns the cart
    items: List[CartItem]  # List of items in the cart