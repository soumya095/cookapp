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
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap" rel="stylesheet">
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
            <a href="{% url 'home' %}" class="flex items-center space-x-3 rtl:space-x-reverse">
                <span class="self-center text-3xl font-bold whitespace-nowrap gradient-text tracking-tight">TiffinSathi</span>
            </a>
            
            <div class="flex md:order-2 space-x-3 rtl:space-x-reverse">
                {% if user.is_authenticated %}
                <form method="post" action="{% url 'logout' %}">
                    {% csrf_token %}
                    <button type="submit" class="text-white bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-600 hover:to-purple-700 focus:ring-4 focus:outline-none focus:ring-indigo-300 font-medium rounded-full text-sm px-5 py-2.5 text-center shadow-lg hover-lift">Logout ({{ user.username }})</button>
                </form>
                {% else %}
                <a href="{% url 'login' %}" class="text-white bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-600 hover:to-purple-700 font-medium rounded-full text-sm px-5 py-2.5 text-center shadow-lg hover-lift">Login</a>
                {% endif %}
            </div>
            
            <div class="items-center justify-between hidden w-full md:flex md:w-auto md:order-1">
                <ul class="flex flex-col p-4 md:p-0 mt-4 font-medium md:space-x-8 rtl:space-x-reverse md:flex-row md:mt-0 md:border-0 border border-gray-100 rounded-lg bg-gray-50 md:bg-transparent">
                    {% if user.is_authenticated %}
                        {% if user.cook_profile %}
                            <li><a href="{% url 'cook_dashboard' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 md:p-0 transition-colors">Dashboard</a></li>
                            <li><a href="{% url 'manage_customers' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 md:p-0 transition-colors">Customers</a></li>
                            <li><a href="{% url 'manage_menu' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 md:p-0 transition-colors">Menu</a></li>
                            <li><a href="{% url 'track_deliveries' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 md:p-0 transition-colors">Deliveries</a></li>
                            <li><a href="{% url 'cook_polls' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 md:p-0 transition-colors">Polls</a></li>
                        {% else %}
                            <li><a href="{% url 'customer_dashboard' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 md:p-0 transition-colors">Dashboard</a></li>
                            <li><a href="{% url 'customer_wallet' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 md:p-0 transition-colors">Wallet</a></li>
                            <li><a href="{% url 'customer_polls' %}" class="block py-2 px-3 text-gray-700 rounded hover:text-indigo-600 md:p-0 transition-colors">Polls</a></li>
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
                    <div class="p-4 rounded-xl shadow-sm border {% if message.tags == 'error' %}bg-red-50 text-red-800 border-red-200{% else %}bg-green-50 text-green-800 border-green-200{% endif %} animate-fade-in-down flex items-center">
                        {{ message }}
                    </div>
                {% endfor %}
            </div>
        {% endif %}
        
        {% block content %}{% endblock %}
    </main>

    <footer class="bg-white border-t border-gray-200 py-6 mt-12 text-center text-gray-500 text-sm">
        &copy; 2026 TiffinSathi Premium. All rights reserved.
    </footer>
</body>
<script>
    function toggleModal(modalID){
        document.getElementById(modalID).classList.toggle("hidden");
    }
</script>
</html>"""

templates['registration/login.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="flex items-center justify-center min-h-[70vh]">
    <div class="w-full max-w-md glass-card p-10 rounded-3xl shadow-2xl hover-lift relative overflow-hidden">
        <div class="absolute -top-16 -right-16 w-32 h-32 bg-purple-300 rounded-full mix-blend-multiply filter blur-2xl opacity-50 animate-blob"></div>
        <div class="absolute -bottom-16 -left-16 w-32 h-32 bg-indigo-300 rounded-full mix-blend-multiply filter blur-2xl opacity-50 animate-blob animation-delay-2000"></div>
        
        <h2 class="text-3xl font-extrabold mb-8 text-center gradient-text relative z-10">Welcome Back</h2>
        
        <form method="post" class="relative z-10">
            {% csrf_token %}
            <div class="mb-5 relative">
                <input class="w-full px-4 py-3 bg-white/60 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent transition-all peer placeholder-transparent" id="id_username" name="username" type="text" placeholder="Username" required>
                <label class="absolute left-4 -top-2.5 bg-transparent text-sm text-gray-600 transition-all peer-placeholder-shown:text-base peer-placeholder-shown:text-gray-400 peer-placeholder-shown:top-3 peer-focus:-top-2.5 peer-focus:text-sm peer-focus:text-indigo-600 bg-white px-1" for="id_username">Username</label>
            </div>
            <div class="mb-8 relative">
                <input class="w-full px-4 py-3 bg-white/60 border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent transition-all peer placeholder-transparent" id="id_password" name="password" type="password" placeholder="Password" required>
                <label class="absolute left-4 -top-2.5 bg-transparent text-sm text-gray-600 transition-all peer-placeholder-shown:text-base peer-placeholder-shown:text-gray-400 peer-placeholder-shown:top-3 peer-focus:-top-2.5 peer-focus:text-sm peer-focus:text-indigo-600 bg-white px-1" for="id_password">Password</label>
            </div>
            <button class="w-full bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-600 hover:to-purple-700 text-white font-bold py-3 px-4 rounded-xl shadow-lg transform transition hover:scale-[1.02]" type="submit">
                Sign In
            </button>
        </form>
        <div class="mt-8 text-center text-sm font-medium relative z-10">
            <p class="text-gray-500 mb-3">Don't have an account?</p>
            <div class="flex justify-center space-x-4">
                <a href="{% url 'signup_customer' %}" class="text-indigo-600 hover:text-indigo-800 underline decoration-indigo-300 decoration-2 underline-offset-4">Join as Customer</a>
                <a href="{% url 'signup_cook' %}" class="text-purple-600 hover:text-purple-800 underline decoration-purple-300 decoration-2 underline-offset-4">Join as Cook</a>
            </div>
        </div>
    </div>
</div>
{% endblock %}"""

templates['registration/signup.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="flex items-center justify-center min-h-[70vh]">
    <div class="w-full max-w-lg glass-card p-10 rounded-3xl shadow-2xl relative overflow-hidden">
        <h2 class="text-3xl font-extrabold mb-8 text-center gradient-text">Sign Up as {{ role }}</h2>
        <form method="post">
            {% csrf_token %}
            {% for field in form %}
                <div class="mb-5">
                    <label class="block text-gray-700 text-sm font-semibold mb-2">{{ field.label }}</label>
                    <div class="[&>input]:w-full [&>input]:px-4 [&>input]:py-3 [&>input]:bg-gray-50 [&>input]:border [&>input]:border-gray-200 [&>input]:rounded-xl [&>input]:focus:ring-2 [&>input]:focus:ring-indigo-500 [&>input]:focus:border-transparent [&>input]:transition-all">
                        {{ field }}
                    </div>
                    {% if field.errors %}
                        <p class="text-red-500 text-xs italic mt-1">{{ field.errors.0 }}</p>
                    {% endif %}
                </div>
            {% endfor %}
            <button class="w-full bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-600 hover:to-purple-700 text-white font-bold py-3 px-4 rounded-xl shadow-lg transform transition hover:scale-[1.02] mt-4" type="submit">
                Create Account
            </button>
        </form>
    </div>
</div>
{% endblock %}"""

templates['cook/dashboard.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="mb-10 flex justify-between items-end">
    <div>
        <h1 class="text-4xl font-extrabold text-gray-900 tracking-tight">Overview Dashboard</h1>
        <p class="text-gray-500 mt-2 text-lg">Manage your smart tiffin business operations effectively.</p>
    </div>
    <div class="text-right">
        <p class="text-sm text-gray-500">Today's Date</p>
        <p class="font-bold text-xl text-indigo-700">{% now "jS F Y" %}</p>
    </div>
</div>

<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
    <div class="glass-card p-8 rounded-2xl shadow-lg hover-lift border-b-4 border-indigo-500 relative overflow-hidden">
        <div class="absolute -right-4 -bottom-4 opacity-10 text-8xl">👥</div>
        <p class="text-gray-500 font-semibold uppercase tracking-wider text-sm mb-2">Total Customers</p>
        <h3 class="text-5xl font-extrabold text-gray-800">{{ total_customers }}</h3>
    </div>
    
    <div class="glass-card p-8 rounded-2xl shadow-lg hover-lift border-b-4 border-green-500 relative overflow-hidden">
        <div class="absolute -right-4 -bottom-4 opacity-10 text-8xl">✅</div>
        <p class="text-gray-500 font-semibold uppercase tracking-wider text-sm mb-2">Delivered Today</p>
        <h3 class="text-5xl font-extrabold text-gray-800">{{ delivered_today }}</h3>
    </div>
    
    <div class="glass-card p-8 rounded-2xl shadow-lg hover-lift border-b-4 border-yellow-500 relative overflow-hidden">
        <div class="absolute -right-4 -bottom-4 opacity-10 text-8xl">⏳</div>
        <p class="text-gray-500 font-semibold uppercase tracking-wider text-sm mb-2">Pending Meals</p>
        <h3 class="text-5xl font-extrabold text-gray-800">{{ pending_customers }}</h3>
    </div>
    
    <div class="glass-card p-8 rounded-2xl shadow-lg hover-lift border-b-4 border-red-500 relative overflow-hidden {% if low_balance > 0 %}animate-pulse-slow{% endif %}">
        <div class="absolute -right-4 -bottom-4 opacity-10 text-8xl">⚠️</div>
        <p class="text-gray-500 font-semibold uppercase tracking-wider text-sm mb-2">Low Balance (<₹100)</p>
        <h3 class="text-5xl font-extrabold {% if low_balance > 0 %}text-red-600{% else %}text-gray-800{% endif %}">{{ low_balance }}</h3>
    </div>
</div>

<div class="mt-12 grid grid-cols-1 lg:grid-cols-2 gap-8">
    <div class="glass-card p-8 rounded-3xl shadow-lg">
        <h2 class="text-2xl font-bold mb-4 flex items-center"><span class="bg-indigo-100 text-indigo-600 p-2 rounded-lg mr-3">🚀</span> Quick Actions</h2>
        <div class="grid grid-cols-2 gap-4">
            <a href="{% url 'manage_menu' %}" class="block text-center p-6 border border-gray-100 rounded-xl hover:bg-indigo-50 hover:border-indigo-200 transition-colors cursor-pointer group">
                <span class="text-3xl block mb-2 group-hover:scale-110 transition-transform">🍲</span>
                <span class="font-semibold text-gray-700 group-hover:text-indigo-700">Add Today's Menu</span>
            </a>
            <a href="{% url 'track_deliveries' %}" class="block text-center p-6 border border-gray-100 rounded-xl hover:bg-indigo-50 hover:border-indigo-200 transition-colors cursor-pointer group">
                <span class="text-3xl block mb-2 group-hover:scale-110 transition-transform">🚚</span>
                <span class="font-semibold text-gray-700 group-hover:text-indigo-700">Start Deliveries</span>
            </a>
        </div>
    </div>
</div>
<style>
    .animate-pulse-slow { animation: pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite; }
</style>
{% endblock %}"""

templates['cook/customers.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="mb-8 flex justify-between items-center">
    <div>
        <h1 class="text-3xl font-extrabold text-gray-900 tracking-tight">Customer Management</h1>
        <p class="text-gray-500 mt-1">Control balances, pricing, subscriptions, and status.</p>
    </div>
</div>

<div class="glass-card shadow-xl rounded-2xl overflow-hidden border border-gray-100 relative z-10">
    <div class="overflow-x-auto">
        <table class="min-w-full divide-y divide-gray-200">
            <thead class="bg-gray-50/80 backdrop-blur-sm">
                <tr>
                    <th class="px-6 py-4 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Customer Info</th>
                    <th class="px-6 py-4 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Wallet Balance</th>
                    <th class="px-6 py-4 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Price/Meal</th>
                    <th class="px-6 py-4 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Status</th>
                    <th class="px-6 py-4 text-right text-xs font-bold text-gray-500 uppercase tracking-wider">Actions</th>
                </tr>
            </thead>
            <tbody class="divide-y divide-gray-100 bg-white/50">
                {% for c in customers %}
                <tr class="hover:bg-indigo-50/30 transition-colors">
                    <td class="px-6 py-5 whitespace-nowrap">
                        <div class="flex items-center">
                            <div class="h-10 w-10 flex-shrink-0 bg-indigo-100 rounded-full flex items-center justify-center text-indigo-700 font-bold text-lg">
                                {{ c.user.username|make_list|first|upper }}
                            </div>
                            <div class="ml-4">
                                <div class="text-sm font-bold text-gray-900">{{ c.user.username }}</div>
                                <div class="text-sm text-gray-500">{{ c.user.email }}</div>
                            </div>
                        </div>
                    </td>
                    <td class="px-6 py-5 whitespace-nowrap">
                        <span class="text-lg font-bold {% if c.balance < 100 %}text-red-500{% else %}text-emerald-600{% endif %}">₹{{ c.balance }}</span>
                        <br>
                        <button onclick="toggleModal('addBalModal{{ c.id }}')" class="text-xs text-indigo-600 font-semibold hover:underline mt-1">+ Add Money</button>
                    </td>
                    <td class="px-6 py-5 whitespace-nowrap text-sm text-gray-700 font-semibold">
                        ₹{{ c.per_meal_price }}
                    </td>
                    <td class="px-6 py-5 whitespace-nowrap">
                        {% if c.is_active %}
                            <span class="px-3 py-1 inline-flex text-xs leading-5 font-bold rounded-full bg-green-100 text-green-800 border border-green-200 shadow-sm">Active</span>
                        {% else %}
                            <span class="px-3 py-1 inline-flex text-xs leading-5 font-bold rounded-full bg-red-100 text-red-800 border border-red-200 shadow-sm">Inactive</span>
                        {% endif %}
                        
                        {% if c.subscription_paused_until %}
                            <span class="block text-xs text-orange-500 font-semibold mt-1">⏸ Paused till: {{ c.subscription_paused_until }}</span>
                        {% endif %}
                    </td>
                    <td class="px-6 py-5 whitespace-nowrap text-right text-sm font-medium">
                        <button onclick="toggleModal('editModal{{ c.id }}')" class="bg-gray-100 text-gray-700 hover:bg-gray-200 hover:text-indigo-600 px-4 py-2 rounded-lg transition-colors font-semibold shadow-sm">Edit / Pause</button>
                    </td>
                </tr>

                <!-- Add Balance Modal -->
                <div id="addBalModal{{ c.id }}" class="hidden fixed inset-0 bg-gray-900 bg-opacity-50 overflow-y-auto h-full w-full z-50 backdrop-blur-sm flex items-center justify-center">
                    <div class="bg-white p-8 rounded-3xl shadow-2xl w-96 transform transition-all relative">
                        <h3 class="text-2xl font-bold mb-6 text-gray-800">Add Wallet Balance</h3>
                        <p class="text-gray-500 mb-6">Customer: <strong>{{ c.user.username }}</strong></p>
                        <form method="post">
                            {% csrf_token %}
                            <input type="hidden" name="action" value="add_balance">
                            <input type="hidden" name="customer_id" value="{{ c.id }}">
                            <div class="mb-6 relative">
                                <span class="absolute left-4 top-3 text-gray-500 font-bold">₹</span>
                                <input type="number" name="amount" min="1" class="w-full pl-8 pr-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:ring-2 focus:ring-green-500 focus:outline-none font-bold text-lg" placeholder="0.00" required>
                            </div>
                            <div class="flex justify-end space-x-3">
                                <button type="button" onclick="toggleModal('addBalModal{{ c.id }}')" class="px-4 py-2 bg-gray-100 text-gray-700 rounded-xl font-bold hover:bg-gray-200">Cancel</button>
                                <button type="submit" class="px-5 py-2 bg-green-500 text-white rounded-xl font-bold hover:bg-green-600 shadow-lg hover:shadow-xl transition-all">Add Money</button>
                            </div>
                        </form>
                    </div>
                </div>

                <!-- Edit Customer Modal -->
                <div id="editModal{{ c.id }}" class="hidden fixed inset-0 bg-gray-900 bg-opacity-50 overflow-y-auto h-full w-full z-50 backdrop-blur-sm flex items-center justify-center">
                    <div class="bg-white p-8 rounded-3xl shadow-2xl w-full max-w-md transform transition-all">
                        <h3 class="text-2xl font-bold mb-6 text-gray-800">Edit Settings: {{ c.user.username }}</h3>
                        <form method="post" class="space-y-5">
                            {% csrf_token %}
                            <input type="hidden" name="action" value="edit">
                            <input type="hidden" name="customer_id" value="{{ c.id }}">
                            
                            <div>
                                <label class="block text-sm font-bold text-gray-700 mb-2">Price Per Meal (₹)</label>
                                <input type="number" step="0.01" name="per_meal_price" value="{{ c.per_meal_price }}" class="w-full px-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:outline-none" required>
                            </div>
                            
                            <label class="flex items-center space-x-3 cursor-pointer p-3 border border-gray-100 rounded-xl bg-gray-50 hover:bg-gray-100 transition-colors">
                                <input type="checkbox" name="is_active" class="w-5 h-5 text-indigo-600 rounded focus:ring-indigo-500 border-gray-300" {% if c.is_active %}checked{% endif %}>
                                <span class="font-bold text-gray-700">Account is Active</span>
                            </label>

                            <div>
                                <label class="block text-sm font-bold text-gray-700 mb-2">Pause Subscription Until (Optional)</label>
                                <input type="date" name="pause_until" value="{{ c.subscription_paused_until|date:'Y-m-d' }}" class="w-full px-4 py-3 bg-gray-50 border border-gray-200 rounded-xl focus:ring-2 focus:ring-orange-500 focus:outline-none">
                                <p class="text-xs text-gray-500 mt-2">Meals will not be generated for this user until this date.</p>
                            </div>

                            <div class="flex justify-end space-x-3 mt-8">
                                <button type="button" onclick="toggleModal('editModal{{ c.id }}')" class="px-4 py-2 bg-gray-100 text-gray-700 rounded-xl font-bold hover:bg-gray-200">Cancel</button>
                                <button type="submit" class="px-5 py-2 bg-indigo-600 text-white rounded-xl font-bold hover:bg-indigo-700 shadow-lg hover:shadow-xl transition-all">Save Changes</button>
                            </div>
                        </form>
                    </div>
                </div>

                {% endfor %}
            </tbody>
        </table>
    </div>
</div>
{% endblock %}"""

templates['cook/menu.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="mb-8">
    <h1 class="text-3xl font-extrabold text-gray-900 tracking-tight">Daily Menu Management</h1>
    <p class="text-gray-500 mt-1">Publish today's menu or declare a holiday.</p>
</div>

<div class="grid grid-cols-1 lg:grid-cols-12 gap-10">
    <div class="lg:col-span-5 relative">
        <div class="glass-card p-8 rounded-3xl shadow-xl sticky top-24">
            <h2 class="text-2xl font-bold mb-6 flex items-center"><span class="bg-indigo-100 p-2 rounded-lg mr-3 text-indigo-600">✍️</span> Post New Menu</h2>
            <form method="post" class="space-y-5">
                {% csrf_token %}
                <input type="hidden" name="action" value="add">
                
                <div>
                    <label class="block text-sm font-bold text-gray-700 mb-2">Date</label>
                    <div class="[&>input]:w-full [&>input]:px-4 [&>input]:py-3 [&>input]:bg-gray-50 [&>input]:border [&>input]:border-gray-200 [&>input]:rounded-xl [&>input]:focus:ring-2 [&>input]:focus:ring-indigo-500 [&>input]:focus:outline-none">
                        {{ form.date }}
                    </div>
                </div>
                
                <div>
                    <label class="block text-sm font-bold text-gray-700 mb-2">Meal Timings</label>
                    <div class="[&>select]:w-full [&>select]:px-4 [&>select]:py-3 [&>select]:bg-gray-50 [&>select]:border [&>select]:border-gray-200 [&>select]:rounded-xl [&>select]:focus:ring-2 [&>select]:focus:ring-indigo-500 [&>select]:focus:outline-none cursor-pointer">
                        {{ form.meal_type }}
                    </div>
                </div>

                <div>
                    <label class="block text-sm font-bold text-gray-700 mb-2">Menu Items</label>
                    <div class="[&>textarea]:w-full [&>textarea]:h-32 [&>textarea]:px-4 [&>textarea]:py-3 [&>textarea]:bg-gray-50 [&>textarea]:border [&>textarea]:border-gray-200 [&>textarea]:rounded-xl [&>textarea]:focus:ring-2 [&>textarea]:focus:ring-indigo-500 [&>textarea]:focus:outline-none [&>textarea]:resize-none">
                        {{ form.items }}
                    </div>
                </div>
                
                <label class="flex items-center space-x-3 cursor-pointer p-4 border border-orange-200 rounded-xl bg-orange-50 hover:bg-orange-100 transition-colors">
                    <div class="[&>input]:w-6 [&>input]:h-6 [&>input]:text-orange-600 [&>input]:rounded [&>input]:border-orange-300 [&>input]:focus:ring-orange-500">
                        {{ form.is_holiday }}
                    </div>
                    <span class="font-bold text-orange-800">Declare Holiday (No meals)</span>
                </label>

                <button type="submit" class="w-full bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 text-white font-bold py-3.5 px-4 rounded-xl shadow-lg hover-lift mt-6">Publish To Customers</button>
            </form>
        </div>
    </div>
    
    <div class="lg:col-span-7 space-y-6">
        <h2 class="text-2xl font-bold mb-6 border-b pb-4">Menu Timeline</h2>
        
        {% for menu in menus %}
        <div class="glass-card p-6 rounded-2xl shadow-md border hover-lift relative group overflow-hidden">
            <div class="absolute top-0 right-0 w-2 h-full {% if menu.is_holiday %}bg-orange-400{% else %}bg-indigo-500{% endif %}"></div>
            
            <div class="flex justify-between items-start">
                <div>
                    <div class="flex items-center mb-2">
                        <span class="text-xl font-bold mr-3">{{ menu.date|date:"j M, Y" }}</span>
                        <span class="px-3 py-1 bg-gray-100 text-gray-700 text-xs font-bold uppercase rounded-full tracking-wider shadow-sm">{{ menu.meal_type }}</span>
                    </div>
                    {% if menu.is_holiday %}
                        <p class="text-orange-600 font-bold flex items-center"><span class="text-2xl mr-2">🏖</span> Holiday Declared - No meals for today.</p>
                    {% else %}
                        <p class="text-gray-700 text-lg leading-relaxed mt-3 border-l-2 border-indigo-200 pl-4 py-1 italic">{{ menu.items }}</p>
                    {% endif %}
                </div>
                
                <!-- Delete form -->
                <form method="post" onsubmit="return confirm('Are you sure you want to delete this menu?');">
                    {% csrf_token %}
                    <input type="hidden" name="action" value="delete">
                    <input type="hidden" name="menu_id" value="{{ menu.id }}">
                    <button type="submit" class="text-red-400 hover:text-red-600 bg-red-50 hover:bg-red-100 p-2 rounded-lg transition-colors shadow-sm" title="Delete Menu">
                        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"></path></svg>
                    </button>
                </form>
            </div>
        </div>
        {% empty %}
        <div class="text-center p-12 glass-card rounded-2xl border-dashed border-2 border-gray-300">
            <div class="text-5xl mb-4 opacity-50">🍽</div>
            <p class="text-gray-500 font-medium text-lg">No past menus found. Start creating!</p>
        </div>
        {% endfor %}
    </div>
</div>
{% endblock %}"""

templates['cook/deliveries.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="mb-8 bg-gradient-to-r from-indigo-600 to-purple-600 p-8 rounded-3xl shadow-xl text-white flex justify-between items-center relative overflow-hidden">
    <div class="absolute -right-20 -bottom-20 opacity-10 text-9xl">🚀</div>
    <div class="relative z-10">
        <h1 class="text-4xl font-extrabold tracking-tight mb-2">Today's Delivery Run</h1>
        <p class="text-indigo-100 text-lg font-medium opacity-90">{{ today|date:"l, j F Y" }}</p>
    </div>
</div>

<div class="glass-card shadow-2xl rounded-2xl border border-gray-100 overflow-hidden">
    <table class="min-w-full divide-y divide-gray-200">
        <thead class="bg-gray-50/80 backdrop-blur-sm">
            <tr>
                <th class="px-8 py-5 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Customer Info</th>
                <th class="px-8 py-5 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Wallet Health</th>
                <th class="px-8 py-5 text-left text-xs font-bold text-gray-500 uppercase tracking-wider">Order Status</th>
                <th class="px-8 py-5 text-right text-xs font-bold text-gray-500 uppercase tracking-wider">Delivery Action</th>
            </tr>
        </thead>
        <tbody class="divide-y divide-gray-100 bg-white/50">
            {% for item in deliveries %}
            <tr class="hover:bg-indigo-50/30 transition-all group">
                <td class="px-8 py-6 whitespace-nowrap">
                    <div class="text-lg font-bold text-gray-900">{{ item.customer.user.username }}</div>
                    <div class="text-sm text-gray-500 font-medium">Charge: ₹{{ item.customer.per_meal_price }}/meal</div>
                </td>
                <td class="px-8 py-6 whitespace-nowrap">
                    <span class="text-2xl font-extrabold {% if item.customer.balance < item.customer.per_meal_price %}text-red-500{% else %}text-emerald-500{% endif %}">₹{{ item.customer.balance }}</span>
                </td>
                <td class="px-8 py-6 whitespace-nowrap">
                    {% if item.status == 'Pending' %}
                        <span class="px-4 py-1.5 inline-flex text-sm leading-5 font-bold rounded-lg bg-yellow-100 text-yellow-800 border border-yellow-200 shadow-sm animate-pulse-slow">Pending</span>
                    {% elif item.status == 'Delivered' %}
                        <span class="px-4 py-1.5 inline-flex text-sm leading-5 font-bold rounded-lg bg-green-100 text-green-800 border border-green-200 shadow-sm"><span class="mr-1">✓</span> Delivered</span>
                    {% elif item.status == 'Skipped' %}
                        <span class="px-4 py-1.5 inline-flex text-sm leading-5 font-bold rounded-lg bg-gray-200 text-gray-800 border border-gray-300 shadow-sm">Skipped by User</span>
                    {% endif %}
                </td>
                <td class="px-8 py-6 whitespace-nowrap text-right">
                    {% if item.status == 'Pending' %}
                        <form method="post" class="inline">
                            {% csrf_token %}
                            <input type="hidden" name="customer_id" value="{{ item.customer.id }}">
                            <input type="hidden" name="action" value="Delivered">
                            <button type="submit" class="bg-indigo-600 hover:bg-indigo-700 text-white font-bold px-6 py-3 rounded-xl shadow-lg hover-lift transition-all {% if item.customer.balance < item.customer.per_meal_price %}opacity-40 cursor-not-allowed hover:transform-none hover:shadow-none bg-gray-400{% endif %}" {% if item.customer.balance < item.customer.per_meal_price %}disabled title="Insufficient Funds"{% endif %}>
                                Mark Delivered
                            </button>
                        </form>
                    {% else %}
                        <div class="text-gray-400 text-sm font-bold flex items-center justify-end"><span class="w-2 h-2 rounded-full bg-gray-400 mr-2"></span> Locked</div>
                    {% endif %}
                </td>
            </tr>
            {% empty %}
            <tr>
                <td colspan="4" class="px-8 py-16 text-center text-gray-500">
                    <div class="text-6xl mb-4 opacity-30">📭</div>
                    <p class="text-xl font-bold">No active customers to deliver to right now.</p>
                </td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
</div>
{% endblock %}"""

templates['cook/polls.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="mb-8">
    <h1 class="text-3xl font-extrabold text-gray-900 tracking-tight">Polls & Feedback</h1>
    <p class="text-gray-500 mt-1">Engage with your customers. Discover what they want to eat!</p>
</div>

<div class="grid grid-cols-1 lg:grid-cols-12 gap-10">
    <div class="lg:col-span-5 relative">
        <div class="glass-card p-8 rounded-3xl shadow-xl sticky top-24 border-t-4 border-indigo-500">
            <h2 class="text-2xl font-bold mb-6 text-gray-800">Create New Poll</h2>
            <form method="post" class="space-y-5">
                {% csrf_token %}
                <input type="hidden" name="action" value="add">
                
                {% for field in form %}
                    <div>
                        <label class="block text-sm font-bold text-gray-700 mb-2">{{ field.label }}</label>
                        <div class="[&>input]:w-full [&>input]:px-4 [&>input]:py-3 [&>input]:bg-gray-50 [&>input]:border [&>input]:border-gray-200 [&>input]:rounded-xl [&>input]:focus:ring-2 [&>input]:focus:ring-indigo-500 [&>input]:focus:outline-none">
                            {{ field }}
                        </div>
                    </div>
                {% endfor %}
                <button type="submit" class="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-3.5 px-4 rounded-xl shadow-lg hover-lift mt-6">Launch Poll 🚀</button>
            </form>
        </div>
    </div>
    
    <div class="lg:col-span-7 space-y-6">
        <h2 class="text-2xl font-bold mb-6">Live & Past Polls</h2>
        
        {% for poll in polls %}
            <div class="glass-card p-8 rounded-3xl shadow-lg relative group overflow-hidden border border-gray-100">
                <div class="flex justify-between items-start mb-6">
                    <div>
                        <h3 class="font-extrabold text-2xl text-gray-800">{{ poll.question }}</h3>
                        <p class="text-sm text-gray-500 font-medium mt-1">Published: {{ poll.date }}</p>
                    </div>
                    <form method="post" onsubmit="return confirm('Delete this poll?');">
                        {% csrf_token %}
                        <input type="hidden" name="action" value="delete">
                        <input type="hidden" name="poll_id" value="{{ poll.id }}">
                        <button type="submit" class="text-red-400 hover:text-red-600 bg-red-50 p-2 text-sm font-bold rounded-lg transition-colors border border-red-100">Delete</button>
                    </form>
                </div>
                
                <div class="space-y-4">
                    {% for option in poll.options.all %}
                        <div class="relative">
                            <!-- Basic bar implementation based on vote percentage could go here, but omitted for simplicity -->
                            <div class="flex justify-between items-center p-4 bg-gray-50 border border-gray-200 rounded-xl relative z-10 hover:bg-white hover:shadow-md transition-all">
                                <span class="font-semibold text-gray-700 tracking-wide">{{ option.option_text }}</span>
                                <span class="font-extrabold text-indigo-700 bg-indigo-100 px-3 py-1 rounded-lg">{{ option.votes.count }} {% if option.votes.count == 1 %}vote{% else %}votes{% endif %}</span>
                            </div>
                        </div>
                    {% endfor %}
                </div>
            </div>
        {% empty %}
            <div class="text-center p-12 glass-card rounded-2xl border-dashed border-2 border-gray-300">
                <div class="text-5xl mb-4 opacity-50">📊</div>
                <p class="text-gray-500 font-medium text-lg">No polls active.</p>
            </div>
        {% endfor %}
    </div>
</div>
{% endblock %}"""

templates['customer/dashboard.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="mb-10 text-center md:text-left">
    <h1 class="text-4xl font-extrabold text-gray-900 tracking-tight">Hello, <span class="gradient-text">{{ customer.user.username }}</span>! 👋</h1>
</div>

<div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
    <div class="lg:col-span-2 space-y-8">
        <div class="glass-card p-8 rounded-3xl shadow-xl border-t-4 {% if today_menu.is_holiday %}border-orange-500{% else %}border-indigo-500{% endif %} hover-lift relative overflow-hidden">
            <h2 class="text-2xl font-bold mb-6 text-gray-800">Today's Menu ({{ today }})</h2>
            
            {% if today_menu %}
                {% if today_menu.is_holiday %}
                    <div class="bg-orange-50 border border-orange-200 p-6 rounded-2xl text-orange-800 flex items-center shadow-inner">
                        <span class="text-4xl mr-4">🏖</span>
                        <div>
                            <p class="font-extrabold text-xl">Cook has declared a holiday.</p>
                            <p class="mt-1 font-medium">No meals will be delivered today. Enjoy your day off!</p>
                        </div>
                    </div>
                {% else %}
                    <div class="mb-8">
                        <span class="inline-block bg-indigo-100 text-indigo-800 text-xs px-3 py-1.5 rounded-lg mb-3 uppercase font-extrabold tracking-widest shadow-sm border border-indigo-200">{{ today_menu.meal_type }}</span>
                        <p class="text-gray-700 text-xl font-medium leading-relaxed bg-gray-50 p-6 rounded-2xl border border-gray-100 italic">"{{ today_menu.items }}"</p>
                    </div>
                    
                    <div class="mt-8 border-t border-gray-100 pt-8">
                        {% if order.status == 'Delivered' %}
                            <div class="bg-gradient-to-r from-emerald-400 to-emerald-600 text-white p-6 rounded-2xl text-center shadow-lg transform transition hover:scale-[1.02]">
                                <div class="text-3xl mb-2">✅</div>
                                <div class="font-extrabold text-xl">Meal Delivered Successfully</div>
                            </div>
                        {% elif order.status == 'Skipped' %}
                            <div class="bg-gray-100 border border-gray-300 text-gray-700 p-6 rounded-2xl text-center shadow-inner">
                                <div class="text-3xl mb-2">🚫</div>
                                <div class="font-bold text-lg">You skipped today's meal. No charges applied.</div>
                            </div>
                        {% else %}
                            <div class="bg-white border-2 border-indigo-100 p-6 rounded-2xl flex flex-col sm:flex-row justify-between items-center shadow-lg relative overflow-hidden group">
                                <div class="absolute inset-0 bg-indigo-50 transform -translate-x-full group-hover:translate-x-0 transition-transform duration-500 ease-out z-0"></div>
                                <div class="relative z-10 text-center sm:text-left mb-4 sm:mb-0">
                                    <p class="font-extrabold text-indigo-900 text-xl">Status: Pending Delivery 🕒</p>
                                    <p class="text-sm text-indigo-600 mt-1 font-semibold">Change your mind?</p>
                                </div>
                                <form method="post" action="{% url 'skip_meal' %}" onsubmit="return confirm('Are you sure you want to skip today\\'s meal? You will not be charged.');" class="relative z-10">
                                    {% csrf_token %}
                                    <button type="submit" class="bg-white border-2 border-red-500 text-red-600 hover:bg-red-500 hover:text-white font-bold px-6 py-3 rounded-xl shadow-md transition-all">Skip Meal Today</button>
                                </form>
                            </div>
                        {% endif %}
                    </div>
                {% endif %}
            {% else %}
                <div class="text-center p-10 bg-gray-50 rounded-2xl border-dashed border-2 border-gray-200">
                    <p class="text-gray-500 font-bold text-lg">Menu for today hasn't been posted yet.</p>
                </div>
            {% endif %}
        </div>
    </div>

    <div class="glass-card p-8 rounded-3xl shadow-xl">
        <h2 class="text-2xl font-bold mb-6 text-gray-800 border-b pb-4">Digital Wallet</h2>
        <div class="text-center py-6 bg-gray-50 rounded-2xl border border-gray-100 mb-6 relative overflow-hidden">
            <div class="absolute -right-4 -top-4 opacity-5 text-6xl">💰</div>
            <p class="text-5xl font-extrabold {% if customer.balance < customer.per_meal_price %}text-red-500{% else %}text-emerald-500{% endif %}">₹{{ customer.balance }}</p>
            <div class="mx-auto w-16 h-1 bg-gray-200 mt-4 mb-2 rounded-full"></div>
            <p class="text-sm text-gray-500 font-bold uppercase tracking-wider">Meal Price: ₹{{ customer.per_meal_price }}</p>
        </div>
        
        {% if customer.balance < customer.per_meal_price %}
            <div class="bg-red-50 text-red-800 border-l-4 border-red-500 p-4 rounded-lg text-sm mb-6 shadow-sm font-medium">
                ⚠️ Low balance. Add money directly via Cook to prevent delivery holds.
            </div>
        {% endif %}
        
        <a href="{% url 'customer_wallet' %}" class="block w-full text-center bg-gray-900 text-white font-bold text-lg mt-4 py-4 rounded-xl hover:bg-gray-800 shadow-lg hover-lift transition-all">View All Transactions</a>
        <a href="{% url 'customer_polls' %}" class="block w-full text-center border-2 border-indigo-600 text-indigo-600 font-bold text-lg mt-4 py-4 rounded-xl hover:bg-indigo-50 shadow-sm transition-all">Vote on Polls 🗳</a>
    </div>
</div>
{% endblock %}"""

templates['customer/wallet.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="mb-10 text-center">
    <h1 class="text-4xl font-extrabold text-gray-900 tracking-tight">Transaction History</h1>
    <p class="text-gray-500 mt-2 text-lg">Complete ledger of your digital wallet.</p>
</div>

<div class="max-w-4xl mx-auto">
    <div class="bg-gradient-to-r from-gray-900 to-gray-800 p-8 rounded-3xl shadow-2xl mb-10 text-center text-white relative overflow-hidden hover-lift">
        <div class="absolute top-0 right-0 w-32 h-32 bg-white opacity-5 rounded-full -mr-10 -mt-10 blur-xl"></div>
        <p class="text-gray-400 uppercase text-sm font-extrabold tracking-widest mb-2 shadow-sm">Current Active Balance</p>
        <p class="text-6xl font-extrabold">₹{{ customer.balance }}</p>
    </div>

    <div class="glass-card shadow-xl rounded-3xl overflow-hidden border border-gray-100 pt-2">
        <table class="min-w-full divide-y divide-gray-100">
            <tbody class="divide-y divide-gray-100 bg-white/50">
                {% for t in transactions %}
                <tr class="hover:bg-gray-50/50 transition-colors">
                    <td class="px-8 py-6">
                        <div class="flex items-center">
                            <div class="h-12 w-12 rounded-full flex items-center justify-center mr-6 shadow-inner {% if t.transaction_type == 'Credit' %}bg-green-100 text-green-600{% else %}bg-red-100 text-red-600{% endif %}">
                                <span class="text-2xl font-bold">{% if t.transaction_type == 'Credit' %}+{% else %}-{% endif %}</span>
                            </div>
                            <div>
                                <p class="text-lg font-bold text-gray-900">{{ t.description }}</p>
                                <p class="text-sm text-gray-500 font-medium">{{ t.date|date:"j M Y, h:i A" }}</p>
                            </div>
                        </div>
                    </td>
                    <td class="px-8 py-6 whitespace-nowrap text-right">
                        <span class="text-2xl font-extrabold {% if t.transaction_type == 'Credit' %}text-emerald-500{% else %}text-gray-900{% endif %}">
                            {% if t.transaction_type == 'Credit' %}+{% else %}-{% endif %}₹{{ t.amount }}
                        </span>
                    </td>
                </tr>
                {% empty %}
                <tr>
                    <td colspan="2" class="px-8 py-16 text-center text-gray-500">
                        <div class="text-5xl opacity-30 mb-4">🧾</div>
                        <p class="text-xl font-bold">No transactions found.</p>
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</div>
{% endblock %}"""

templates['customer/polls.html'] = """{% extends 'base.html' %}
{% block content %}
<div class="mb-10 text-center">
    <h1 class="text-4xl font-extrabold text-gray-900 tracking-tight">Active Polls</h1>
    <p class="text-gray-500 mt-2 text-lg">Have a say in the upcoming menus.</p>
</div>

<div class="grid grid-cols-1 md:grid-cols-2 gap-8 max-w-5xl mx-auto">
    {% for poll in polls %}
        <div class="glass-card p-8 rounded-3xl shadow-xl relative overflow-hidden transition-all hover-lift">
            <h3 class="text-2xl font-extrabold mb-6 text-gray-800 leading-tight">{{ poll.question }}</h3>
            
            {% if poll.id in voted_polls_ids %}
                <div class="bg-green-100 text-green-800 p-4 rounded-xl mb-6 text-center font-bold border border-green-200 shadow-inner">
                    <span class="mr-2">🎉</span> Thanks for voting!
                </div>
                <ul class="space-y-3">
                    {% for option in poll.options.all %}
                        <li class="flex justify-between items-center text-gray-700 bg-gray-50 p-4 rounded-xl border border-gray-100">
                            <span class="font-semibold">{{ option.option_text }}</span>
                            <span class="font-extrabold bg-white px-3 py-1 rounded shadow-sm text-indigo-600">{{ option.votes.count }}</span>
                        </li>
                    {% endfor %}
                </ul>
            {% else %}
                <form method="post" class="space-y-6">
                    {% csrf_token %}
                    <div class="space-y-4">
                        {% for option in poll.options.all %}
                            <label class="flex items-center space-x-4 p-4 border-2 border-gray-100 rounded-xl bg-white hover:bg-indigo-50 hover:border-indigo-200 cursor-pointer transition-all group">
                                <input type="radio" name="option_id" value="{{ option.id }}" class="w-6 h-6 text-indigo-600 focus:ring-indigo-500 border-gray-300" required>
                                <span class="font-bold text-gray-700 group-hover:text-indigo-800 text-lg">{{ option.option_text }}</span>
                            </label>
                        {% endfor %}
                    </div>
                    <button type="submit" class="w-full bg-gradient-to-r from-indigo-600 to-purple-600 hover:from-indigo-700 hover:to-purple-700 text-white font-extrabold py-4 px-4 rounded-xl shadow-lg transform transition hover:scale-[1.02]">Cast Your Vote</button>
                </form>
            {% endif %}
        </div>
    {% empty %}
        <div class="col-span-2 text-center py-20 bg-gray-50 rounded-3xl border-dashed border-2 border-gray-300">
            <div class="text-7xl mb-6 opacity-30">🤔</div>
            <p class="text-2xl font-bold text-gray-500">There are no active polls right now.</p>
        </div>
    {% endfor %}
</div>
{% endblock %}"""


for path, content in templates.items():
    with open(os.path.join(base_dir, path), 'w') as f:
        f.write(content)

print(f"Upgraded {len(templates)} templates with Premium UI aesthetics successfully.")
