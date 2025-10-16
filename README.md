# Flask E-Commerce Project

---

## 🎥 Video Demo
[Movies Streaming Site Demo](https://drive.google.com/file/d/1S395W7m6CiTr-jaPTDqZbf_gD_QOy0KH/view?usp=drive_link)

---

## Project Overview
This is a **full-stack e-commerce application** built with **Flask**, featuring:  
- **Back-End API** (Flask REST endpoints + SQLite3 DB, runs on port **5000**)  
- **Front-End** (Flask + Jinja2 + Native JS, runs on port **5050**)  

Users can sign up, log in, edit their profile, browse products, and manage a shopping cart with session-based authentication.

---

## API Endpoints (Back-End)

### User Authentication
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/signup` | POST | Register a new user |
| `/login` | POST | Log in a user |
| `/logout` | GET | Log out current user |
| `/check` | GET | Check login status |
| `/delete` | DELETE | Delete logged-in user |

### Profile Management
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/edit/username` | PUT | Update username |
| `/edit/email` | PUT | Update email |
| `/edit/password` | PUT | Update password |

### Products
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/products` | GET | List all products |
| `/product/<name>` | GET | Search products by name |

### Cart Management
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/cart` | GET | Get user cart items |
| `/cart` | POST | Add product to cart |
| `/cart` | DELETE | Remove product from cart |
| `/cart/clear` | DELETE | Clear all items from cart |

---

## Features
- Session-based authentication with password hashing
- Input validation (username, email, password)
- Product management with stock control
- Cart operations: add, remove, clear
- CORS enabled for front-end consumption
- JSON responses for API consumption

---



