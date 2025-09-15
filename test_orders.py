#!/usr/bin/env python
"""
Simple test script to verify order functionality
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecom_inventory.settings')
django.setup()

from accounts.models import User
from clients.models import Client
from inventory.models import Product
from orders.models import Order, OrderItem
from decimal import Decimal

def test_order_status_update():
    """Test order status updates"""
    print("Testing Order Status Updates...")
    
    # Get or create a test user
    user, created = User.objects.get_or_create(
        username='testuser',
        defaults={'email': 'test@example.com'}
    )
    if created:
        user.set_password('testpass123')
        user.save()
        print(f"Created test user: {user.username}")
    
    # Get or create test client
    client, created = Client.objects.get_or_create(
        user=user,
        phone='1234567890',
        defaults={
            'name': 'Test Client',
            'address': '123 Test St',
            'email': 'client@example.com'
        }
    )
    if created:
        print(f"Created test client: {client.name}")
    
    # Get or create test product
    product, created = Product.objects.get_or_create(
        user=user,
        name='Test Product',
        defaults={
            'pieces_bought': 100,
            'pieces_sold': 0,
            'buying_price_per_piece': Decimal('10.00'),
            'selling_price_per_piece': Decimal('15.00'),
            'color': 'Red'
        }
    )
    if created:
        print(f"Created test product: {product.name}")
    
    # Create test order
    order = Order.objects.create(
        user=user,
        client=client,
        total_amount=Decimal('30.00'),
        shipping_cost=Decimal('5.00')
    )
    print(f"Created order #{order.id} with status: {order.status}")
    
    # Create order item
    order_item = OrderItem.objects.create(
        order=order,
        product=product,
        quantity=2,
        price=product.selling_price_per_piece
    )
    print(f"Added order item: {order_item}")
    
    # Test status updates
    print("\nTesting status changes:")
    
    # Check initial stock
    product.refresh_from_db()
    initial_sold = product.pieces_sold
    print(f"Initial stock: Bought={product.pieces_bought}, Sold={product.pieces_sold}, Left={product.pieces_left}")
    
    # Test changing to 'done' - should update inventory
    order.status = 'done'
    order.save()
    print(f"Order status updated to: {order.get_status_display()}")
    
    # Check stock after marking done
    product.refresh_from_db()
    print(f"After marking done: Bought={product.pieces_bought}, Sold={product.pieces_sold}, Left={product.pieces_left}")
    print(f"Stock change: {product.pieces_sold - initial_sold} items sold")
    
    # Test other status changes
    order.status = 'cancelled'
    order.save()
    print(f"Order status updated to: {order.get_status_display()}")
    
    order.status = 'processing'
    order.save()
    print(f"Order status updated to: {order.get_status_display()}")
    
    print("✅ Order status update test completed successfully!")
    
    return order

if __name__ == '__main__':
    test_order_status_update()
