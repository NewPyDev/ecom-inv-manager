import os

templates = {
    'inventory/product_confirm_delete.html': '''{% extends 'base.html' %}
{% block title %}Delete Product{% endblock %}
{% block content %}
<div class="row">
    <div class="col-md-6 offset-md-3">
        <div class="card">
            <div class="card-header"><h4>Delete Product</h4></div>
            <div class="card-body">
                <p>Are you sure you want to delete "{{ product.name }}"?</p>
                <form method="post">
                    {% csrf_token %}
                    <button type="submit" class="btn btn-danger">Delete</button>
                    <a href="{% url 'product_list' %}" class="btn btn-secondary">Cancel</a>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}''',
    
    'orders/order_list.html': '''{% extends 'base.html' %}
{% block title %}Current Orders{% endblock %}
{% block content %}
<h1>Current Orders</h1>
<a href="{% url 'order_create' %}" class="btn btn-primary mb-3">Create New Order</a>
{% if orders %}
<table class="table">
    <thead>
        <tr><th>Order #</th><th>Client</th><th>Status</th><th>Total</th><th>Actions</th></tr>
    </thead>
    <tbody>
        {% for order in orders %}
        <tr>
            <td>{{ order.id }}</td>
            <td>{{ order.client.name }}</td>
            <td>{{ order.get_status_display }}</td>
            <td>${{ order.total_amount }}</td>
            <td><a href="{% url 'order_detail' order.pk %}" class="btn btn-sm btn-primary">View</a></td>
        </tr>
        {% endfor %}
    </tbody>
</table>
{% else %}
<p>No processing orders.</p>
{% endif %}
{% endblock %}''',
    
    'orders/order_history.html': '''{% extends 'base.html' %}
{% block title %}Order History{% endblock %}
{% block content %}
<h1>Order History</h1>
{% if orders %}
<table class="table">
    <thead>
        <tr><th>Order #</th><th>Client</th><th>Status</th><th>Total</th><th>Date</th></tr>
    </thead>
    <tbody>
        {% for order in orders %}
        <tr>
            <td>{{ order.id }}</td>
            <td>{{ order.client.name }}</td>
            <td>{{ order.get_status_display }}</td>
            <td>${{ order.total_amount }}</td>
            <td>{{ order.created_at|date:"M d, Y" }}</td>
        </tr>
        {% endfor %}
    </tbody>
</table>
{% else %}
<p>No completed orders yet.</p>
{% endif %}
{% endblock %}''',
    
    'orders/order_create.html': '''{% extends 'base.html' %}
{% block title %}Create Order{% endblock %}
{% block content %}
<h1>Create New Order</h1>
<div class="alert alert-info">Order creation form will be implemented here.</div>
<a href="{% url 'order_list' %}" class="btn btn-secondary">Back to Orders</a>
{% endblock %}''',
    
    'orders/order_detail.html': '''{% extends 'base.html' %}
{% block title %}Order #{{ order.id }}{% endblock %}
{% block content %}
<h1>Order #{{ order.id }}</h1>
<div class="card">
    <div class="card-body">
        <p><strong>Client:</strong> {{ order.client.name }}</p>
        <p><strong>Status:</strong> {{ order.get_status_display }}</p>
        <p><strong>Total:</strong> ${{ order.total_amount }}</p>
        <p><strong>Created:</strong> {{ order.created_at }}</p>
    </div>
</div>
<a href="{% url 'order_list' %}" class="btn btn-secondary mt-3">Back to Orders</a>
{% endblock %}''',
    
    'clients/client_list.html': '''{% extends 'base.html' %}
{% block title %}Clients{% endblock %}
{% block content %}
<h1>Clients</h1>
{% if clients %}
<table class="table">
    <thead>
        <tr><th>Name</th><th>Phone</th><th>Email</th><th>Actions</th></tr>
    </thead>
    <tbody>
        {% for client in clients %}
        <tr>
            <td>{{ client.name }}</td>
            <td>{{ client.phone }}</td>
            <td>{{ client.email|default:"-" }}</td>
            <td><a href="{% url 'client_detail' client.pk %}" class="btn btn-sm btn-primary">View</a></td>
        </tr>
        {% endfor %}
    </tbody>
</table>
{% else %}
<p>No clients yet.</p>
{% endif %}
{% endblock %}''',
    
    'clients/client_detail.html': '''{% extends 'base.html' %}
{% block title %}{{ client.name }}{% endblock %}
{% block content %}
<h1>{{ client.name }}</h1>
<div class="card">
    <div class="card-body">
        <p><strong>Phone:</strong> {{ client.phone }}</p>
        <p><strong>Email:</strong> {{ client.email|default:"-" }}</p>
        <p><strong>Address:</strong> {{ client.address }}</p>
        <p><strong>Total Orders:</strong> {{ client.total_orders }}</p>
    </div>
</div>
<a href="{% url 'client_list' %}" class="btn btn-secondary mt-3">Back to Clients</a>
{% endblock %}''',
    
    'reports/reports.html': '''{% extends 'base.html' %}
{% block title %}Reports{% endblock %}
{% block content %}
<h1>Reports & Analytics</h1>
<div class="row">
    <div class="col-md-3">
        <div class="card">
            <div class="card-body">
                <h5>Total Revenue</h5>
                <h3>${{ total_revenue|floatformat:2 }}</h3>
            </div>
        </div>
    </div>
    <div class="col-md-3">
        <div class="card">
            <div class="card-body">
                <h5>Total Costs</h5>
                <h3>${{ total_buying_cost|floatformat:2 }}</h3>
            </div>
        </div>
    </div>
    <div class="col-md-3">
        <div class="card">
            <div class="card-body">
                <h5>Profit</h5>
                <h3>${{ profit|floatformat:2 }}</h3>
            </div>
        </div>
    </div>
    <div class="col-md-3">
        <div class="card">
            <div class="card-body">
                <h5>Total Orders</h5>
                <h3>{{ total_orders }}</h3>
            </div>
        </div>
    </div>
</div>
{% endblock %}'''
}

# Create templates
for path, content in templates.items():
    full_path = os.path.join('templates', path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Created: {full_path}")

print("All stub templates created successfully!")
