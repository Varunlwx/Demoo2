# ZEECLOTHS Website

A modern, responsive fashion website with authentication system built with Flask and Python.

## Features

- 🔐 **Secure Login System** - User authentication with session management
- 🎨 **Modern UI/UX** - Clean, responsive design with glassmorphism effects
- ✨ **Smooth Animations** - Enhanced user experience with modern CSS animations
- 📱 **Mobile Responsive** - Optimized for all device sizes
- 🌐 **Network Access** - Accessible via local network IP address
- 🔄 **Session Management** - Persistent login sessions
- 📝 **User Registration** - New user account creation

## Demo Credentials

- **Admin User:**
  - Username: `admin`
  - Password: `admin123`

- **Demo User:**
  - Username: `user`
  - Password: `user123`

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project files**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the server:**
   ```bash
   python server.py
   ```

4. **Access the website:**
   - **Local access:** http://localhost:5000
   - **Network access:** http://YOUR_IP_ADDRESS:5000

## Usage

1. **First Visit:** You'll be redirected to the login page
2. **Login:** Use the demo credentials above or register a new account
3. **Main Page:** After successful login, you'll see the ZEECLOTHS homepage
4. **Logout:** Click the "Logout" button in the navigation bar

## File Structure

```
zecloths-website/
├── server.py              # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── index.html        # Main homepage
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   └── 404.html         # Error page
└── static/              # Static assets
    ├── css/
    │   ├── styles.css    # Main styles
    │   └── login.css     # Login page styles
    └── images/
        └── background.jpg # Background image
```

## Security Features

- **Session Management:** Secure user sessions with Flask
- **Password Validation:** Minimum 6 characters required
- **Input Sanitization:** Form validation and sanitization
- **CSRF Protection:** Built-in Flask CSRF protection

## Customization

### Adding New Users
Edit the `USERS` dictionary in `server.py`:

```python
USERS = {
    'newuser': {
        'password': 'newpassword',
        'name': 'New User',
        'email': 'newuser@example.com'
    }
}
```

### Changing Port
Modify the `PORT` variable in `server.py`:

```python
PORT = 8080  # Change to your preferred port
```

### Styling
- Main styles: `static/css/styles.css`
- Login styles: `static/css/login.css`

## Production Deployment

For production deployment, consider:

1. **Database Integration:** Replace in-memory user storage with a proper database
2. **Password Hashing:** Use bcrypt or similar for password security
3. **Environment Variables:** Store sensitive data in environment variables
4. **HTTPS:** Enable SSL/TLS encryption
5. **WSGI Server:** Use Gunicorn or uWSGI instead of Flask development server

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, change the `PORT` variable in `server.py`

### Network Access Issues
- Ensure your firewall allows connections on the specified port
- Check that the server is running on `0.0.0.0` (all interfaces)

### Static Files Not Loading
- Ensure the `static/` directory structure is correct
- Check file permissions

## License

This project is for educational and demonstration purposes.

## Support

For issues or questions, please check the troubleshooting section above or review the Flask documentation.
