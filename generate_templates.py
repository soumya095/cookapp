import os

base_dir = "/Users/soumyaranjanbiswal/Desktop/cookapp/templates"
os.makedirs(base_dir, exist_ok=True)
os.makedirs(os.path.join(base_dir, 'registration'), exist_ok=True)
os.makedirs(os.path.join(base_dir, 'cook'), exist_ok=True)
os.makedirs(os.path.join(base_dir, 'customer'), exist_ok=True)

templates = {}

templates['base.html'] = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TiffinSathi</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gray-50 text-gray-800 font-sans">
    <nav class="bg-indigo-600 text-white shadow-md">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex justify-between h-16 items-center">
                <div class="flex-shrink-0 font-bold text-xl">
                    <a href="{% url 'home' %}">🍱 TiffinSathi</a>
                </div>
                <div class="flex space-x-4">
                    {% if user.is_authenticated %}
                        {% if user.cook_profile %}
                            <a href="{% url 'cook_dashboard' %}" class="hover:bg-indigo-500 px-3 py-2 rounded-md">Dashboard</a>
                            <a href="{% url 'manage_customers' %}" class="hover:bg-indigo-500 px-3 py-2 rounded-md">Customers</a>
                            <a href="{% url 'manage_menu' %}" class="hover:bg-indigo-500 px-3 py-2 rounded-md">Menu</a>
                            <a href="{% url 'track_deliveries' %}" class="hover:bg-indigo-500 px-3 py-2 rounded-md">Deliveries</a>
                            <a href="{% url 'cook_polls' %}" class="hover:bg-indigo-500 px-3 py-2 rounded-md">Polls</a>
                        {% else %}
                            <a href="{% url 'customer_dashboard' %}" class="hover:bg-indigo-500 px-3 py-2 rounded-md">Dashboard</a>
                            <a href="{% url 'customer_wallet' %}" class="hover:bg-indigo-500 px-3 py-2 rounded-md">Wallet</a>
                            <a href="{% url 'customer_polls' %}" class="hover:bg-indigo-500 px-3 py-2 rounded-md">Polls</a>
                        {% endif %}
                        <form method="post" action="{% url 'logout' %}" class="inline">
                            {% csrf_token %}
                            <button type="submit" class="hover:bg-indigo-500 px-3 py-2 rounded-md">Logout</button>
                        </form>
                    {% else %}
                        <a href="{% url 'login' %}" class="hover:bg-indigo-500 px-3 py-2 rounded-md">Login</a>
                    {% endif %}
                </div>
            </div>
        </div>
    </nav>

    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {% if messages %}
            <div class="mb-4">
                {% for message in messages %}
                    <div class="p-4 rounded-md {% if message.tags == 'error' %}bg-red-100 text-red-700{% else %}bg-green-100 text-green-700{% endif %}">
                        {{ message }}
                    </div>
                {% endfor %}
            </div>
        {% endif %}
        
        {% block content %}{% endblock %}
    </main>
</body>
</html>"""

templates['registration/login.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="max-w-md mx-auto bg-white p-8 rounded-lg shadow">
    <h2 class="text-2xl font-bold mb-6 text-center">Login to TiffinSathi</h2>
    <form method="post">
        {% csrf_token %}
        <div class="mb-4">
            <label class="block text-gray-700 text-sm font-bold mb-2" for="id_username">Username</label>
            <input class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 leading-tight focus:outline-none focus:ring-2 focus:ring-indigo-500" id="id_username" name="username" type="text" required>
        </div>
        <div class="mb-6">
            <label class="block text-gray-700 text-sm font-bold mb-2" for="id_password">Password</label>
            <input class="shadow appearance-none border rounded w-full py-2 px-3 text-gray-700 mb-3 leading-tight focus:outline-none focus:ring-2 focus:ring-indigo-500" id="id_password" name="password" type="password" required>
        </div>
        <div class="flex items-center justify-between">
            <button class="bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline w-full" type="submit">
                Sign In
            </button>
        </div>
    </form>
    <div class="mt-6 text-center text-sm">
        <p>Don't have an account?</p>
        <a href="{% url 'signup_customer' %}" class="text-indigo-600 hover:text-indigo-800 mr-4">Join as Customer</a>
        <a href="{% url 'signup_cook' %}" class="text-indigo-600 hover:text-indigo-800">Join as Cook</a>
    </div>
</div>
{% endblock %}"""

templates['registration/signup.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="max-w-md mx-auto bg-white p-8 rounded-lg shadow">
    <h2 class="text-2xl font-bold mb-6 text-center">Sign Up as {{ role }}</h2>
    <form method="post">
        {% csrf_token %}
        {% for field in form %}
            <div class="mb-4">
                <label class="block text-gray-700 text-sm font-bold mb-2">{{ field.label }}</label>
                {{ field }}
                {% if field.errors %}
                    <p class="text-red-500 text-xs italic">{{ field.errors.0 }}</p>
                {% endif %}
            </div>
        {% endfor %}
        <button class="bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-2 px-4 rounded focus:outline-none focus:shadow-outline w-full" type="submit">
            Sign Up
        </button>
    </form>
</div>
<style>
    input { width: 100%; padding: 0.5rem; border: 1px solid #d1d5db; border-radius: 0.25rem; }
</style>
{% endblock %}"""

templates['cook/dashboard.html'] = """{% extends 'base.html' %}
{% block content %}
<h1 class="text-3xl font-bold mb-6">Cook Dashboard</h1>
<div class="grid grid-cols-1 md:grid-cols-4 gap-6">
    <div class="bg-white p-6 rounded-lg shadow border-l-4 border-indigo-500">
        <h3 class="text-gray-500 text-sm font-medium uppercase">Total Customers</h3>
        <p class="text-3xl font-bold text-gray-800">{{ total_customers }}</p>
    </div>
    <div class="bg-white p-6 rounded-lg shadow border-l-4 border-green-500">
        <h3 class="text-gray-500 text-sm font-medium uppercase">Delivered Today</h3>
        <p class="text-3xl font-bold text-gray-800">{{ delivered_today }}</p>
    </div>
    <div class="bg-white p-6 rounded-lg shadow border-l-4 border-yellow-500">
        <h3 class="text-gray-500 text-sm font-medium uppercase">Pending Today</h3>
        <p class="text-3xl font-bold text-gray-800">{{ pending_customers }}</p>
    </div>
    <div class="bg-white p-6 rounded-lg shadow border-l-4 border-red-500">
        <h3 class="text-gray-500 text-sm font-medium uppercase">Low Balance (< 100)</h3>
        <p class="text-3xl font-bold text-gray-800">{{ low_balance }}</p>
    </div>
</div>
{% endblock %}"""

templates['cook/customers.html'] = """{% extends 'base.html' %}
{% block content %}
<h1 class="text-3xl font-bold mb-6">Manage Customers</h1>
<div class="bg-white shadow rounded-lg overflow-hidden">
    <table class="min-w-full divide-y divide-gray-200">
        <thead class="bg-gray-50">
            <tr>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Name</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Balance</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Price/Meal</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
            </tr>
        </thead>
        <tbody class="bg-white divide-y divide-gray-200">
            {% for c in customers %}
            <tr>
                <td class="px-6 py-4 whitespace-nowrap">{{ c.user.username }}</td>
                <td class="px-6 py-4 whitespace-nowrap font-bold {% if c.balance < 100 %}text-red-500{% else %}text-green-500{% endif %}">₹{{ c.balance }}</td>
                <td class="px-6 py-4 whitespace-nowrap">₹{{ c.per_meal_price }}</td>
                <td class="px-6 py-4 whitespace-nowrap">
                    {% if c.is_active %}<span class="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 text-green-800">Active</span>{% else %}<span class="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-red-100 text-red-800">Inactive</span>{% endif %}
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                    <form method="post" class="flex items-center space-x-2">
                        {% csrf_token %}
                        <input type="hidden" name="customer_id" value="{{ c.id }}">
                        <input type="number" name="amount" placeholder="Amount" class="border rounded px-2 py-1 w-24">
                        <button type="submit" class="bg-green-600 hover:bg-green-700 text-white px-3 py-1 rounded text-sm">Add ₹</button>
                    </form>
                </td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
</div>
{% endblock %}"""

templates['cook/menu.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="grid grid-cols-1 md:grid-cols-2 gap-8">
    <div>
        <h2 class="text-2xl font-bold mb-4">Add Menu</h2>
        <div class="bg-white p-6 rounded-lg shadow">
            <form method="post">
                {% csrf_token %}
                {% for field in form %}
                    <div class="mb-4">
                        <label class="block text-gray-700 text-sm font-bold mb-2">{{ field.label }}</label>
                        {{ field }}
                    </div>
                {% endfor %}
                <button type="submit" class="bg-indigo-600 text-white px-4 py-2 rounded mt-2">Save Menu</button>
            </form>
        </div>
    </div>
    <div>
        <h2 class="text-2xl font-bold mb-4">Past Menus</h2>
        <div class="bg-white shadow rounded-lg overflow-hidden">
            <ul class="divide-y divide-gray-200">
                {% for menu in menus %}
                <li class="p-4">
                    <div class="flex justify-between">
                        <span class="font-bold">{{ menu.date }}</span>
                        <span class="text-sm px-2 py-1 bg-gray-100 rounded">{{ menu.meal_type }}</span>
                    </div>
                    {% if menu.is_holiday %}
                        <p class="text-red-500 mt-2">Holiday (No Meals)</p>
                    {% else %}
                        <p class="text-gray-600 mt-2">{{ menu.items }}</p>
                    {% endif %}
                </li>
                {% endfor %}
            </ul>
        </div>
    </div>
</div>
<style>
    input, select, textarea { width: 100%; border: 1px solid #d1d5db; border-radius: 0.25rem; padding: 0.5rem; }
    input[type='checkbox'] { width: auto; }
</style>
{% endblock %}"""

templates['cook/deliveries.html'] = """{% extends 'base.html' %}
{% block content %}
<h1 class="text-3xl font-bold mb-6">Today's Deliveries ({{ today }})</h1>
<div class="bg-white shadow rounded-lg overflow-hidden">
    <table class="min-w-full divide-y divide-gray-200">
        <thead class="bg-gray-50">
            <tr>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Customer</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Balance</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
            </tr>
        </thead>
        <tbody class="bg-white divide-y divide-gray-200">
            {% for item in deliveries %}
            <tr>
                <td class="px-6 py-4 whitespace-nowrap">{{ item.customer.user.username }}</td>
                <td class="px-6 py-4 whitespace-nowrap font-bold {% if item.customer.balance < item.customer.per_meal_price %}text-red-500{% endif %}">₹{{ item.customer.balance }}</td>
                <td class="px-6 py-4 whitespace-nowrap">
                    {% if item.status == 'Pending' %}<span class="px-2 py-1 bg-yellow-100 text-yellow-800 rounded">Pending</span>{% endif %}
                    {% if item.status == 'Delivered' %}<span class="px-2 py-1 bg-green-100 text-green-800 rounded">Delivered</span>{% endif %}
                    {% if item.status == 'Skipped' %}<span class="px-2 py-1 bg-gray-100 text-gray-800 rounded">Skipped</span>{% endif %}
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                    {% if item.status == 'Pending' %}
                        <form method="post" class="inline">
                            {% csrf_token %}
                            <input type="hidden" name="customer_id" value="{{ item.customer.id }}">
                            <input type="hidden" name="action" value="Delivered">
                            <button type="submit" class="bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-1 rounded text-sm {% if item.customer.balance < item.customer.per_meal_price %}opacity-50 cursor-not-allowed{% endif %}" {% if item.customer.balance < item.customer.per_meal_price %}disabled{% endif %}>
                                Mark Delivered
                            </button>
                        </form>
                    {% else %}
                        <span class="text-gray-500 text-sm">Action Completed</span>
                    {% endif %}
                </td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
</div>
{% endblock %}"""

templates['cook/polls.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="grid grid-cols-1 md:grid-cols-2 gap-8">
    <div>
        <h2 class="text-2xl font-bold mb-4">Create a Poll</h2>
        <div class="bg-white p-6 rounded-lg shadow">
            <form method="post">
                {% csrf_token %}
                {% for field in form %}
                    <div class="mb-4">
                        <label class="block text-gray-700 text-sm font-bold mb-2">{{ field.label }}</label>
                        {{ field }}
                    </div>
                {% endfor %}
                <button type="submit" class="bg-indigo-600 text-white px-4 py-2 rounded mt-2">Publish Poll</button>
            </form>
        </div>
    </div>
    <div>
        <h2 class="text-2xl font-bold mb-4">Active & Past Polls</h2>
        <div class="space-y-4">
            {% for poll in polls %}
                <div class="bg-white p-4 rounded-lg shadow">
                    <h3 class="font-bold text-lg mb-2">{{ poll.question }} <span class="text-sm text-gray-500 font-normal">({{ poll.date }})</span></h3>
                    <ul class="space-y-2">
                        {% for option in poll.options.all %}
                            <li class="flex justify-between text-gray-700">
                                <span>{{ option.option_text }}</span>
                                <span class="font-bold border px-2 rounded">{{ option.votes.count }} votes</span>
                            </li>
                        {% endfor %}
                    </ul>
                </div>
            {% endfor %}
        </div>
    </div>
</div>
<style>
    input { width: 100%; border: 1px solid #d1d5db; border-radius: 0.25rem; padding: 0.5rem; }
</style>
{% endblock %}"""

templates['customer/dashboard.html'] = """{% extends 'base.html' %}
{% block content %}
<h1 class="text-3xl font-bold mb-6">Hello, {{ customer.user.username }}!</h1>

<div class="grid grid-cols-1 md:grid-cols-3 gap-6">
    <div class="bg-white p-6 rounded-lg shadow col-span-2">
        <h2 class="text-xl font-bold border-b pb-2 mb-4">Today's Menu ({{ today }})</h2>
        {% if today_menu %}
            {% if today_menu.is_holiday %}
                <div class="bg-yellow-100 p-4 rounded text-yellow-800">
                    <p class="font-bold">Today is a holiday!</p>
                    <p>No meals will be delivered today.</p>
                </div>
            {% else %}
                <div class="mb-4">
                    <span class="inline-block bg-indigo-100 text-indigo-800 text-xs px-2 py-1 rounded mb-2 uppercase font-semibold">{{ today_menu.meal_type }}</span>
                    <p class="text-gray-700 text-lg">{{ today_menu.items }}</p>
                </div>
                
                <div class="mt-6 border-t pt-4">
                    {% if order.status == 'Delivered' %}
                        <div class="bg-green-100 text-green-800 p-3 rounded text-center font-bold">Meal Delivered Successfully</div>
                    {% elif order.status == 'Skipped' %}
                        <div class="bg-gray-100 text-gray-800 p-3 rounded text-center font-bold">You skipped today's meal</div>
                    {% else %}
                        <div class="bg-blue-50 border border-blue-200 p-4 rounded flex justify-between items-center">
                            <div>
                                <p class="font-bold text-blue-800">Meal Status: Pending Delivery</p>
                                <p class="text-xs text-blue-600 mt-1">Don't want food today?</p>
                            </div>
                            <form method="post" action="{% url 'skip_meal' %}" onsubmit="return confirm('Are you sure you want to skip today\\'s meal?');">
                                {% csrf_token %}
                                <button type="submit" class="bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded shadow">Cancel/Skip Today's Meal</button>
                            </form>
                        </div>
                    {% endif %}
                </div>
            {% endif %}
        {% else %}
            <p class="text-gray-500 italic">Menu for today hasn't been uploaded yet.</p>
        {% endif %}
    </div>

    <div class="bg-white p-6 rounded-lg shadow">
        <h2 class="text-xl font-bold border-b pb-2 mb-4">Wallet Balance</h2>
        <div class="text-center py-4">
            <p class="text-4xl font-bold {% if customer.balance < customer.per_meal_price %}text-red-500{% else %}text-green-500{% endif %}">₹{{ customer.balance }}</p>
            <p class="text-sm text-gray-500 mt-2">Price per meal: ₹{{ customer.per_meal_price }}</p>
        </div>
        {% if customer.balance < customer.per_meal_price %}
            <div class="bg-red-100 text-red-800 p-3 rounded text-sm mt-4">
                <strong>Warning:</strong> Low balance. Your delivery might be stopped. Please add money.
            </div>
        {% endif %}
        <a href="{% url 'customer_wallet' %}" class="block w-full text-center border border-indigo-600 text-indigo-600 mt-4 py-2 rounded hover:bg-indigo-50">View Transactions</a>
    </div>
</div>
{% endblock %}"""

templates['customer/wallet.html'] = """{% extends 'base.html' %}
{% block content %}
<h1 class="text-3xl font-bold mb-6">Wallet Transactions</h1>
<div class="bg-white p-6 rounded-lg shadow mb-6 inline-block">
    <p class="text-gray-500 uppercase text-sm font-bold">Current Balance</p>
    <p class="text-3xl font-bold text-gray-800">₹{{ customer.balance }}</p>
</div>

<div class="bg-white shadow rounded-lg overflow-hidden">
    <table class="min-w-full divide-y divide-gray-200">
        <thead class="bg-gray-50">
            <tr>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Date & Time</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Description</th>
                <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Amount</th>
            </tr>
        </thead>
        <tbody class="bg-white divide-y divide-gray-200">
            {% for t in transactions %}
            <tr>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">{{ t.date|date:"d M Y, h:i A" }}</td>
                <td class="px-6 py-4 whitespace-nowrap">{{ t.description }}</td>
                <td class="px-6 py-4 whitespace-nowrap font-bold {% if t.transaction_type == 'Credit' %}text-green-600{% else %}text-red-500{% endif %}">
                    {% if t.transaction_type == 'Credit' %}+{% else %}-{% endif %}₹{{ t.amount }}
                </td>
            </tr>
            {% empty %}
            <tr><td colspan="3" class="px-6 py-4 text-center text-gray-500">No transactions found.</td></tr>
            {% endfor %}
        </tbody>
    </table>
</div>
{% endblock %}"""

templates['customer/polls.html'] = """{% extends 'base.html' %}
{% block content %}
<h1 class="text-3xl font-bold mb-6">Active Polls</h1>
<div class="grid grid-cols-1 md:grid-cols-2 gap-6">
    {% for poll in polls %}
        <div class="bg-white p-6 rounded-lg shadow">
            <h3 class="text-xl font-bold border-b pb-2 mb-4">{{ poll.question }}</h3>
            {% if poll.id in voted_polls_ids %}
                <div class="bg-green-50 text-green-800 p-3 rounded mb-4 text-center">You have already voted!</div>
                <ul class="space-y-2">
                    {% for option in poll.options.all %}
                        <li class="flex justify-between text-gray-700 bg-gray-50 p-2 rounded">
                            <span>{{ option.option_text }}</span>
                            <span class="font-bold">{{ option.votes.count }} votes</span>
                        </li>
                    {% endfor %}
                </ul>
            {% else %}
                <form method="post">
                    {% csrf_token %}
                    <div class="space-y-3">
                        {% for option in poll.options.all %}
                            <label class="flex items-center space-x-3 p-3 border rounded hover:bg-gray-50 cursor-pointer">
                                <input type="radio" name="option_id" value="{{ option.id }}" class="form-radio h-5 w-5 text-indigo-600" required>
                                <span>{{ option.option_text }}</span>
                            </label>
                        {% endfor %}
                    </div>
                    <button type="submit" class="w-full mt-4 bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-2 px-4 rounded">Submit Vote</button>
                </form>
            {% endif %}
        </div>
    {% empty %}
        <div class="col-span-2 text-center py-12 bg-white rounded shadow">
            <p class="text-gray-500">There are no active polls right now.</p>
        </div>
    {% endfor %}
</div>
{% endblock %}"""

for path, content in templates.items():
    with open(os.path.join(base_dir, path), 'w') as f:
        f.write(content)

print(f"Generated {len(templates)} templates successfully.")
