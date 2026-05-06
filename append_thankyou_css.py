import os

css_to_add = """
/* THANK YOU SCREEN STYLES */
.thankyou-wrapper {
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    overflow: hidden;
}

.thankyou-card {
    background: rgba(10, 10, 15, 0.85);
    padding: 40px;
    border-radius: 15px;
    border: 2px solid rgba(0, 255, 102, 0.5);
    box-shadow: 0 10px 30px rgba(0,0,0,0.5), inset 0 0 20px rgba(0, 255, 102, 0.2);
    text-align: center;
    width: 90%;
    max-width: 450px;
    z-index: 10;
}

.thankyou-msg {
    font-size: 1.5rem;
    color: #fff;
    margin: 20px 0;
}

.tx-summary {
    background: rgba(255,255,255,0.05);
    padding: 15px;
    border-radius: 10px;
    margin-bottom: 20px;
    border: 1px solid rgba(255,255,255,0.1);
}

.tx-summary h3 {
    font-size: 1.1rem;
    color: var(--neon-blue);
    margin-bottom: 10px;
    text-transform: uppercase;
}

.tx-summary p {
    font-size: 1rem;
    margin: 5px 0;
    color: #ccc;
}

.neon-green {
    color: var(--neon-green);
    font-weight: bold;
    text-shadow: 0 0 10px rgba(0, 255, 102, 0.5);
}

/* Animated Checkmark */
.checkmark-circle {
    width: 80px;
    height: 80px;
    position: relative;
    display: inline-block;
    vertical-align: top;
    margin-bottom: 20px;
}

.checkmark-circle .background {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    background: var(--neon-green);
    position: absolute;
    box-shadow: 0 0 20px var(--neon-green);
}

.checkmark-circle .checkmark {
    border-radius: 5px;
}

.checkmark-circle .checkmark.draw:after {
    animation-duration: 800ms;
    animation-timing-function: ease;
    animation-name: checkmark;
    transform: scaleX(-1) rotate(135deg);
}

.checkmark-circle .checkmark:after {
    opacity: 1;
    height: 40px;
    width: 20px;
    transform-origin: left top;
    border-right: 4px solid #000;
    border-top: 4px solid #000;
    content: '';
    left: 20px;
    top: 40px;
    position: absolute;
}

@keyframes checkmark {
    0% { height: 0; width: 0; opacity: 1; }
    20% { height: 0; width: 20px; opacity: 1; }
    40% { height: 40px; width: 20px; opacity: 1; }
    100% { height: 40px; width: 20px; opacity: 1; }
}

/* Confetti Animation */
.confetti-container {
    position: absolute;
    top: -50px;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 1;
    overflow: hidden;
}

.confetti-piece {
    position: absolute;
    width: 10px;
    height: 20px;
    background: #ffd300;
    top: -20px;
    opacity: 0;
    animation: confettiFall linear infinite;
}

@keyframes confettiFall {
    0% { transform: translateY(0) rotate(0deg); opacity: 1; }
    100% { transform: translateY(100vh) rotate(720deg); opacity: 0; }
}
"""

with open("c:/Users/Arya/Desktop/app_project/static/style.css", "a", encoding="utf-8") as f:
    f.write("\n" + css_to_add)

print("Thank you CSS appended successfully.")
