import os

base_dir = "/Users/soumyaranjanbiswal/Desktop/cookapp/templates"

templates = {}

templates['base.html'] = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TiffinSathi Premium</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        body { font-family: 'Outfit', sans-serif; background-color: #f3f4f6; }
        .glass-card { background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(10px); border: 1px solid rgba(255, 255, 255, 0.2); }
        .hover-lift { transition: transform 0.2s ease, box-shadow 0.2s ease; }
        .hover-lift:hover { transform: translateY(-4px); box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04); }
        .gradient-text { background: linear-gradient(135deg, #4f46e5, #9333ea); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
    </style>
</head>
<body class="text-gray-800 antialiased min-h-screen flex flex-col pt-20">
    <nav class="fixed w-full z-50 top-0 start-0 bg-white/80 backdrop-blur-md border-b border-gray-200 transition-all duration-300 shadow-sm">
        <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between p-4">
            <a href="{% url 'home' %}" class="flex items-center space-x-2">
                <svg class="h-8 w-8 text-indigo-600" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M11 20.9l-8.6-4.5c-.3-.2-.4-.5-.4-.9V6.4c0-.4.2-.7.6-.9l8.6-4.5c.3-.1.6-.1.8 0l8.6 4.5c.3.2.4.5.4.9v9.1c0 .4-.2.7-.6.9l-8.6 4.5c-.2.2-.6.2-.8 0z" opacity="0.3"/>
                    <path d="M12 2v20M2 6.5l10 5.5M22 6.5l-10 5.5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
                <span class="self-center text-3xl font-extrabold whitespace-nowrap gradient-text tracking-tight">TiffinSathi</span>
            </a>
            
            <div class="flex md:order-2 space-x-3">
                {% if user.is_authenticated %}
                <form method="post" action="{% url 'logout' %}">
                    {% csrf_token %}
                    <button type="submit" class="text-white bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-600 hover:to-purple-700 font-bold rounded-full text-sm px-6 py-2.5 text-center shadow-lg hover-lift">Logout ({{ user.username }})</button>
                </form>
                {% else %}
                <a href="{% url 'login' %}" class="text-white bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-600 hover:to-purple-700 font-bold rounded-full text-sm px-6 py-2.5 text-center shadow-lg hover-lift">Login</a>
                {% endif %}
            </div>
            
            <div class="items-center justify-between hidden w-full md:flex md:w-auto md:order-1">
                <ul class="flex flex-col p-4 md:p-0 mt-4 font-bold md:space-x-8 md:flex-row md:mt-0 md:border-0 border border-gray-100 rounded-lg bg-gray-50 md:bg-transparent">
                    {% if user.is_authenticated %}
                        {% if user.cook_profile %}
                            <li><a href="{% url 'cook_dashboard' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 transition-colors">Dashboard</a></li>
                            <li><a href="{% url 'manage_requests' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 transition-colors">Requests</a></li>
                            <li><a href="{% url 'manage_customers' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 transition-colors">Customers</a></li>
                            <li><a href="{% url 'manage_menu' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 transition-colors">Menu</a></li>
                            <li><a href="{% url 'track_deliveries' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 transition-colors">Deliveries</a></li>
                            <li><a href="{% url 'cook_polls' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 transition-colors">Polls</a></li>
                        {% else %}
                            <li><a href="{% url 'customer_dashboard' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 transition-colors">Dashboard</a></li>
                            <li><a href="{% url 'explore_cooks' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 transition-colors">Explore Providers</a></li>
                            <li><a href="{% url 'customer_wallet' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 transition-colors">Wallet</a></li>
                            <li><a href="{% url 'customer_polls' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 transition-colors">Polls</a></li>
                        {% endif %}
                    {% endif %}
                </ul>
            </div>
        </div>
    </nav>

    <main class="flex-grow max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 w-full">
        {% if messages %}
            <div class="mb-6 space-y-2">
                {% for message in messages %}
                    <div class="p-4 rounded-xl shadow-sm border font-semibold {% if message.tags == 'error' %}bg-red-50 text-red-800 border-red-200{% else %}bg-green-50 text-emerald-800 border-green-200{% endif %} flex items-center">
                        {{ message }}
                    </div>
                {% endfor %}
            </div>
        {% endif %}
        
        {% block content %}{% endblock %}
    </main>
</body>
<script>
    function toggleModal(modalID){
        document.getElementById(modalID).classList.toggle("hidden");
    }
</script>
</html>"""

templates['customer/explore.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="mb-10 text-center">
    <h1 class="text-4xl font-extrabold text-gray-900 tracking-tight">Explore Top Providers</h1>
    <p class="text-gray-500 mt-2 text-lg">Find the best homemade meals around you and apply for a subscription.</p>
</div>

{% if pending_request %}
<div class="glass-card mb-10 bg-indigo-50 border-indigo-200 p-6 rounded-2xl flex items-center shadow-lg">
    <div class="text-3xl mr-4">⏳</div>
    <div>
        <h3 class="font-bold text-xl text-indigo-900">Application Pending</h3>
        <p class="text-indigo-700 font-medium font-sm mt-1">You have sent a request to join <strong>{{ pending_request.cook.user.username }}</strong>. Please wait for them to approve you.</p>
    </div>
</div>
{% endif %}

<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
    {% for cook in cooks %}
        <div class="glass-card p-8 rounded-3xl shadow-xl hover-lift relative group overflow-hidden border border-gray-100 flex flex-col justify-between">
            <div>
                <div class="flex justify-between items-start mb-4">
                    <h2 class="text-2xl font-extrabold text-gray-800">{{ cook.user.username }}</h2>
                    <span class="flex items-center bg-yellow-100 text-yellow-800 text-sm font-bold px-3 py-1 rounded-full"><span class="mr-1">⭐</span> {{ cook.rating }}</span>
                </div>
                <p class="text-gray-600 font-medium mb-6 line-clamp-3">"{{ cook.description }}"</p>
                <div class="bg-gray-50 rounded-xl p-4 mb-6 border border-gray-100">
                    <p class="text-xs text-gray-500 font-bold uppercase tracking-wider mb-1">Monthly Approx</p>
                    <p class="text-2xl font-extrabold text-indigo-600">₹{{ cook.monthly_subscription_price }}</p>
                </div>
            </div>
            
            <form method="post" class="w-full">
                {% csrf_token %}
                <input type="hidden" name="cook_id" value="{{ cook.id }}">
                <button type="submit" {% if pending_request %}disabled{% endif %} class="w-full {% if pending_request %}bg-gray-300 text-gray-500 cursor-not-allowed{% else %}bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 text-white shadow-lg hover-lift{% endif %} font-bold py-3.5 px-4 rounded-xl transition-all">
                    {% if pending_request %}Cannot Apply (Request Pending){% else %}Request to Join{% endif %}
                </button>
            </form>
        </div>
    {% empty %}
        <div class="col-span-full text-center py-20 bg-gray-50 rounded-3xl border-dashed border-2 border-gray-300">
            <div class="text-7xl mb-6 opacity-30">🧑‍🍳</div>
            <p class="text-2xl font-bold text-gray-500">No cooks available right now. Check back soon!</p>
        </div>
    {% endfor %}
</div>
{% endblock %}"""

templates['cook/requests.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="mb-8">
    <h1 class="text-3xl font-extrabold text-gray-900 tracking-tight">Joining Requests</h1>
    <p class="text-gray-500 mt-1">Review customers who want your tiffin service.</p>
</div>

<div class="glass-card shadow-xl rounded-2xl overflow-hidden border border-gray-100">
    <table class="min-w-full divide-y divide-gray-200">
        <thead class="bg-gray-50/80 backdrop-blur-sm">
            <tr>
                <th class="px-6 py-4 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Customer Info</th>
                <th class="px-6 py-4 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Date Applied</th>
                <th class="px-6 py-4 text-right text-xs font-bold text-gray-500 uppercase tracking-wider">Actions</th>
            </tr>
        </thead>
        <tbody class="divide-y divide-gray-100 bg-white/50">
            {% for req in requests %}
            <tr class="hover:bg-indigo-50/30 transition-colors">
                <td class="px-6 py-5 whitespace-nowrap">
                    <div class="text-lg font-bold text-gray-900">{{ req.customer.user.username }}</div>
                    <div class="text-sm font-semibold text-gray-500">{{ req.customer.user.email }}</div>
                </td>
                <td class="px-6 py-5 whitespace-nowrap text-sm font-semibold text-gray-700">{{ req.date_requested|date:"M j, Y, h:i A" }}</td>
                <td class="px-6 py-5 whitespace-nowrap text-right space-x-2">
                    <form method="post" class="inline">
                        {% csrf_token %}
                        <input type="hidden" name="request_id" value="{{ req.id }}">
                        <input type="hidden" name="action" value="Reject">
                        <button type="submit" class="bg-red-50 text-red-600 hover:bg-red-100 px-4 py-2 rounded-lg font-bold shadow-sm transition-colors border border-red-100">Reject</button>
                    </form>
                    <form method="post" class="inline">
                        {% csrf_token %}
                        <input type="hidden" name="request_id" value="{{ req.id }}">
                        <input type="hidden" name="action" value="Approve">
                        <button type="submit" class="bg-emerald-500 text-white hover:bg-emerald-600 px-5 py-2 rounded-lg font-bold shadow-md hover-lift transition-colors">Approve</button>
                    </form>
                </td>
            </tr>
            {% empty %}
            <tr>
                <td colspan="3" class="px-6 py-16 text-center text-gray-500">
                    <div class="text-5xl opacity-30 mb-4">📥</div>
                    <p class="text-xl font-bold">No pending requests right now.</p>
                </td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
</div>
{% endblock %}"""


for path, content in templates.items():
    with open(os.path.join(base_dir, path), 'w') as f:
        f.write(content)

print("Upgraded specific templates with Explore + MultiTenant capabilities.")
