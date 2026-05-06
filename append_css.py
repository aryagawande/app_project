import os

css_to_add = """
/* WELCOME SCREEN STYLES */
.welcome-card {
    max-width: 450px;
}

.welcome-title {
    font-size: 1.4rem;
    color: #fff;
    margin-bottom: 30px;
    line-height: 1.5;
}

.lang-options {
    display: flex;
    flex-direction: column;
    gap: 15px;
    width: 100%;
}

.lang-btn {
    width: 100%;
    padding: 18px 20px;
    border-radius: 12px;
    font-size: 1.3rem;
    font-weight: bold;
    font-family: 'Orbitron', sans-serif;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 15px;
    cursor: pointer;
    transition: all 0.3s ease;
    border: 2px solid transparent;
    color: #fff;
    text-shadow: 1px 1px 2px rgba(0,0,0,0.5);
    box-shadow: 0 5px 15px rgba(0,0,0,0.3);
}

.lang-btn:hover {
    transform: scale(1.05) translateY(-2px);
}

.flag {
    font-size: 1.8rem;
}

/* Distinct Accent Colors for Buttons */
.btn-english {
    background: linear-gradient(135deg, #1e3c72, #2a5298);
    border-color: #4facfe;
}
.btn-english:hover {
    box-shadow: 0 10px 20px rgba(79, 172, 254, 0.4);
}

.btn-hindi {
    background: linear-gradient(135deg, #ff9933, #e65c00);
    border-color: #ffcc99;
}
.btn-hindi:hover {
    box-shadow: 0 10px 20px rgba(255, 153, 51, 0.4);
}

.btn-marathi {
    background: linear-gradient(135deg, #00b09b, #96c93d);
    border-color: #c9f086;
}
.btn-marathi:hover {
    box-shadow: 0 10px 20px rgba(0, 176, 155, 0.4);
}

/* Staggered Slide In Animation */
.slide-in-1 { animation: slideInRight 0.5s ease forwards 0.1s; opacity: 0; transform: translateX(50px); }
.slide-in-2 { animation: slideInRight 0.5s ease forwards 0.3s; opacity: 0; transform: translateX(50px); }
.slide-in-3 { animation: slideInRight 0.5s ease forwards 0.5s; opacity: 0; transform: translateX(50px); }

@keyframes slideInRight {
    to {
        opacity: 1;
        transform: translateX(0);
    }
}
"""

with open("c:/Users/Arya/Desktop/app_project/static/style.css", "a", encoding="utf-8") as f:
    f.write("\n" + css_to_add)

print("CSS appended successfully.")
