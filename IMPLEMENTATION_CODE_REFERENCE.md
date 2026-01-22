# Implementation Details & Code Snippets

## Views Implementation

### login_home View
```python
@require_http_methods(["GET"])
def login_home(request):
    """Home page to select between patient and doctor login"""
    if request.user.is_authenticated:
        if request.user.role == 'patient':
            return redirect('patient_dashboard')
        elif request.user.role == 'doctor':
            return redirect('doctor_dashboard')
        elif request.user.role == 'admin':
            return redirect('admin_dashboard')
    
    return render(request, 'myapp/login_home.html')
```

### patient_login View
```python
@require_http_methods(["GET", "POST"])
def patient_login(request):
    """Patient-specific login view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if not username or not password:
            messages.error(request, 'Please provide both username and password.')
            return render(request, 'myapp/patient_login.html')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            # Check if user is a patient
            if user.role != 'patient':
                messages.error(request, 'Invalid credentials for patient portal.')
                return render(request, 'myapp/patient_login.html')
            
            if user.is_superuser or user.is_staff:
                messages.error(request, 'Admin accounts cannot login through this portal.')
                return render(request, 'myapp/patient_login.html')
            
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('patient_dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'myapp/patient_login.html')
```

### doctor_login View
```python
@require_http_methods(["GET", "POST"])
def doctor_login(request):
    """Doctor-specific login view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if not username or not password:
            messages.error(request, 'Please provide both username and password.')
            return render(request, 'myapp/doctor_login.html')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            # Check if user is a doctor
            if user.role != 'doctor':
                messages.error(request, 'Invalid credentials for doctor portal.')
                return render(request, 'myapp/doctor_login.html')
            
            if user.is_superuser or user.is_staff:
                messages.error(request, 'Admin accounts cannot login through this portal.')
                return render(request, 'myapp/doctor_login.html')
            
            login(request, user)
            messages.success(request, f'Welcome back, Dr. {user.first_name or user.username}!')
            return redirect('doctor_dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'myapp/doctor_login.html')
```

---

## URLs Configuration

### urls.py Updates
```python
from django.urls import path
from . import views

urlpatterns = [
    # Home & Auth
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_home, name='login'),              # Role Selection
    path('patient-login/', views.patient_login, name='patient_login'),
    path('doctor-login/', views.doctor_login, name='doctor_login'),
    path('logout/', views.user_logout, name='logout'),
    
    # ... rest of URLs
]
```

---

## Base Template Update

### Add to base.html (head section)
```html
{% load static %}
<!-- ... other links ... -->
<link rel="stylesheet" href="{% static 'css/style.css' %}">
```

---

## CSS Key Sections

### Login Container Styles
```css
.login-container {
    min-height: calc(100vh - 80px);
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 40px 20px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.login-wrapper {
    width: 100%;
    max-width: 450px;
    background: white;
    border-radius: 12px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.2);
    overflow: hidden;
    animation: slideUp 0.6s ease-out;
}
```

### Patient Header
```css
.patient-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}
```

### Doctor Header
```css
.doctor-header {
    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}
```

### Form Styling
```css
.form-control {
    border: 1px solid var(--border-color);
    border-radius: 6px;
    padding: 10px 15px;
    font-size: 1rem;
    transition: var(--transition);
}

.form-control:focus {
    border-color: var(--secondary-color);
    box-shadow: 0 0 0 3px rgba(52, 152, 219, 0.1);
}
```

---

## HTML Template Snippets

### Patient Login Form Structure
```html
<form method="post" class="login-form" novalidate>
    {% csrf_token %}
    
    {% if messages %}
        <div class="alert-container">
            {% for message in messages %}
                <div class="alert alert-{{ message.tags }} alert-dismissible fade show">
                    {{ message }}
                    <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                </div>
            {% endfor %}
        </div>
    {% endif %}
    
    <div class="form-group">
        <label for="username" class="form-label">Username</label>
        <div class="input-group">
            <span class="input-group-text"><i class="bi bi-person"></i></span>
            <input type="text" class="form-control" id="username" 
                   name="username" placeholder="Enter your username" 
                   required autofocus>
        </div>
    </div>
    
    <div class="form-group">
        <label for="password" class="form-label">Password</label>
        <div class="input-group">
            <span class="input-group-text"><i class="bi bi-lock"></i></span>
            <input type="password" class="form-control" id="password" 
                   name="password" placeholder="Enter your password" required>
        </div>
    </div>
    
    <button type="submit" class="btn btn-login btn-patient">
        <i class="bi bi-box-arrow-in-right"></i> Sign In
    </button>
</form>
```

### Login Home Role Selection
```html
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 30px;">
    <!-- Patient Card -->
    <div onclick="window.location.href='{% url 'patient_login' %}'">
        <div style="font-size: 4rem; color: #667eea;">
            <i class="bi bi-person-heart"></i>
        </div>
        <h3>Patient</h3>
        <p>Access your health assessments and consultations</p>
        <button>Login as Patient <i class="bi bi-arrow-right"></i></button>
    </div>
    
    <!-- Doctor Card -->
    <div onclick="window.location.href='{% url 'doctor_login' %}'">
        <div style="font-size: 4rem; color: #f5576c;">
            <i class="bi bi-hospital"></i>
        </div>
        <h3>Doctor</h3>
        <p>Manage patient consultations and provide medical guidance</p>
        <button>Login as Doctor <i class="bi bi-arrow-right"></i></button>
    </div>
</div>
```

---

## CSS Animations

### slideUp Animation
```css
@keyframes slideUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.login-wrapper {
    animation: slideUp 0.6s ease-out;
}
```

### Bounce Animation
```css
@keyframes bounce {
    0%, 100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-10px);
    }
}

.login-icon {
    animation: bounce 2s infinite;
}
```

---

## Responsive Design Media Queries

### Tablet (768px and below)
```css
@media (max-width: 768px) {
    .login-wrapper {
        margin: 0 15px;
    }
    
    .login-header {
        padding: 30px 20px 20px;
    }
    
    .login-icon {
        font-size: 3rem;
    }
    
    .login-header h1 {
        font-size: 1.6rem;
    }
}
```

### Mobile (576px and below)
```css
@media (max-width: 576px) {
    .login-header {
        padding: 20px 15px 15px;
    }
    
    .login-icon {
        font-size: 2.5rem;
    }
    
    .login-header h1 {
        font-size: 1.3rem;
    }
    
    .login-form {
        padding: 20px;
    }
}
```

---

## Integration with Existing Pages

### Update Home Page Links
```html
{% if user.is_authenticated %}
    <!-- Keep existing dashboard links -->
{% else %}
    <a href="{% url 'login' %}" class="btn btn-primary">Login</a>
    <a href="{% url 'register' %}" class="btn btn-success">Register</a>
{% endif %}
```

### Navbar Login Link
```html
<a href="{% url 'login' %}" class="nav-link">Login</a>
```

---

## Error Handling

### Common Error Messages
1. **Empty Fields**: "Please provide both username and password."
2. **Invalid Credentials**: "Invalid username or password."
3. **Wrong Role**: "Invalid credentials for patient portal."
4. **Admin Account**: "Admin accounts cannot login through this portal."

### Display in Templates
```html
{% if messages %}
    {% for message in messages %}
        <div class="alert alert-{{ message.tags }}">
            {{ message }}
        </div>
    {% endfor %}
{% endif %}
```

---

## Security Features

1. **Role Validation**: Each login view checks if user has correct role
2. **Admin Block**: Prevents admin/staff accounts from using patient/doctor portals
3. **CSRF Protection**: All forms include `{% csrf_token %}`
4. **Password Hashing**: Django automatically hashes passwords
5. **Authentication**: Uses Django's `authenticate()` and `login()` functions
6. **Session Management**: Proper session handling for logged-in users

---

## Performance Tips

1. **CSS Minification**: Minify `style.css` for production
2. **Image Optimization**: Compress any images used in login pages
3. **Lazy Loading**: Load CSS after critical content
4. **Caching**: Set proper cache headers for CSS files
5. **Preload Fonts**: Preload Segoe UI font family
6. **GPU Acceleration**: Use `transform` for animations instead of `left/top`

---

## Browser Compatibility

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+
- ✅ Mobile browsers (iOS Safari, Chrome Mobile)

---

## Testing Scenarios

### Positive Tests
1. ✅ Login with correct patient credentials
2. ✅ Login with correct doctor credentials
3. ✅ Redirect to appropriate dashboard
4. ✅ Session creation
5. ✅ Welcome message display

### Negative Tests
1. ❌ Login with wrong password
2. ❌ Login with invalid username
3. ❌ Patient trying doctor credentials
4. ❌ Doctor trying patient credentials
5. ❌ Empty form submission

### UI Tests
1. ✅ Responsive on mobile
2. ✅ Responsive on tablet
3. ✅ Responsive on desktop
4. ✅ All buttons are clickable
5. ✅ Form fields are properly labeled

---

## Troubleshooting

### Issue: CSS not loading
**Solution**: Ensure `{% load static %}` is in template and check static file configuration

### Issue: Login pages not found
**Solution**: Verify URLs are correctly mapped in `urls.py`

### Issue: Messages not displaying
**Solution**: Check `django.contrib.messages` is in INSTALLED_APPS

### Issue: Animations not working
**Solution**: Check browser compatibility and ensure CSS is loaded

### Issue: Gradients look different on different browsers
**Solution**: CSS includes vendor prefixes for compatibility

---

*Version: 1.0*
*Last Updated: January 18, 2026*
