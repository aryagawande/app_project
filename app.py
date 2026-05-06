import datetime
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "secret123"

# Demo users with transaction history
users = {
    "1234": {"name": "Rahul Sharma", "balance": 15000, "transactions": []},
    "1111": {"name": "Arya", "balance": 5000, "transactions": []},
    "2222": {"name": "Ravi", "balance": 3000, "transactions": []},
    "3333": {"name": "Sneha", "balance": 7000, "transactions": []},
    "4444": {"name": "Kiran", "balance": 10000, "transactions": []},
    "5555": {"name": "Meera", "balance": 2000, "transactions": []},
}

def log_transaction(pin, desc, amount):
    time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    users[pin]["transactions"].append({
        "date": time_str,
        "desc": desc,
        "amount": amount
    })
    # Keep only last 10 transactions
    users[pin]["transactions"] = users[pin]["transactions"][-10:]

# Seed initial transactions for realism
log_transaction("1111", "Initial Deposit", 5000)
log_transaction("2222", "Initial Deposit", 3000)

# Language dictionary
translations = {
    "en": {"welcome": "Welcome", "deposit": "Deposit", "withdraw": "Withdraw",
           "balance": "Balance Inquiry", "mini": "Mini Statement",
           "transfer": "Fund Transfer", "pin": "Change PIN",
           "bill": "Bill Payment", "logout": "Logout", "submit": "Submit", "cancel": "Cancel", "back": "Back to Dashboard", "amount": "Amount", "enter_pin": "Enter PIN", "reenter_pin": "Re-enter PIN", "target_pin": "Target Account PIN", "new_pin": "New PIN", "biller_id": "Biller ID",
           "thank_you": "Thank you for using Global Bank ATM!", "tx_summary": "Transaction Summary", "new_balance": "New Balance", "redirecting": "Redirecting in", "another_tx": "Another Transaction"},
    "hi": {"welcome": "स्वागत है", "deposit": "जमा करें", "withdraw": "निकासी",
           "balance": "बैलेंस पूछताछ", "mini": "मिनी स्टेटमेंट",
           "transfer": "फंड ट्रांसफर", "pin": "पिन बदलें",
           "bill": "बिल भुगतान", "logout": "लॉगआउट", "submit": "जमा करें", "cancel": "रद्द करें", "back": "डैशबोर्ड पर वापस", "amount": "राशि", "enter_pin": "पिन दर्ज करें", "reenter_pin": "पिन फिर से दर्ज करें", "target_pin": "लक्ष्य खाता पिन", "new_pin": "नया पिन", "biller_id": "बिलर आईडी",
           "thank_you": "ग्लोबल बैंक एटीएम का उपयोग करने के लिए धन्यवाद!", "tx_summary": "लेनदेन सारांश", "new_balance": "नया बैलेंस", "redirecting": "रीडायरेक्ट कर रहा है", "another_tx": "अन्य लेनदेन"},
    "mr": {"welcome": "स्वागत आहे", "deposit": "जमा करा", "withdraw": "काढा",
           "balance": "शिल्लक चौकशी", "mini": "मिनी स्टेटमेंट",
           "transfer": "फंड ट्रान्सफर", "pin": "पिन बदला",
           "bill": "बिल पेमेंट", "logout": "लॉगआउट", "submit": "प्रस्तुत करा", "cancel": "रद्द करा", "back": "डॅशबोर्डवर परत", "amount": "रक्कम", "enter_pin": "पिन प्रविष्ट करा", "reenter_pin": "पिन पुन्हा प्रविष्ट करा", "target_pin": "लक्ष्य खाते पिन", "new_pin": "नवीन पिन", "biller_id": "बिलर आयडी",
           "thank_you": "ग्लोबल बँक एटीएम वापरल्याबद्दल धन्यवाद!", "tx_summary": "व्यवहार सारांश", "new_balance": "नवीन शिल्लक", "redirecting": "रीडायरेक्ट करत आहे", "another_tx": "दुसरा व्यवहार"},
}

@app.route("/", methods=["GET", "POST"])
def login():
    # Check if card is blocked
    if session.get("blocked", False):
        return render_template("login.html", blocked=True)

    if request.method == "POST":
        pin = request.form["pin"]
        attempts = session.get("attempts", 0)
        
        if pin in users:
            session["pin"] = pin
            session["lang"] = "en"
            session["attempts"] = 0 # reset attempts on success
            return redirect(url_for("welcome"))
        else:
            attempts += 1
            session["attempts"] = attempts
            if attempts >= 3:
                session["blocked"] = True
                flash("Card Blocked. Too many incorrect attempts.", "error")
                return render_template("login.html", blocked=True)
            else:
                flash(f"Invalid PIN. {3 - attempts} attempts remaining.", "error")
                
    return render_template("login.html", blocked=False)

@app.route("/welcome", methods=["GET", "POST"])
def welcome():
    if "pin" not in session or session["pin"] not in users:
        return redirect(url_for("login"))
    if request.method == "POST":
        session["lang"] = request.form.get("lang", "en")
        return redirect(url_for("dashboard"))
    return render_template("welcome.html", name=users[session["pin"]]["name"])

@app.route("/dashboard")
def dashboard():
    if "pin" not in session or session["pin"] not in users:
        return redirect(url_for("login"))
    lang = session.get("lang", "en")
    return render_template("index.html", t=translations[lang])

@app.route("/option/<action>", methods=["GET", "POST"])
def option(action):
    if "pin" not in session or session["pin"] not in users:
        return redirect(url_for("login"))
    
    lang = session.get("lang", "en")
    t = translations[lang]
    current_pin = session["pin"]
    user_data = users[current_pin]
    
    if request.method == "GET":
        if action == "balance":
            return render_template("balance.html", balance=user_data["balance"], t=t)
        elif action == "mini":
            # Reverse transactions to show newest first
            txs = reversed(user_data["transactions"])
            return render_template("mini_statement.html", transactions=txs, t=t)
        return render_template("option.html", action=action, t=t)

    # POST processing
    auth_pin = request.form.get("pin", "")
    if auth_pin != current_pin and action != "pin":
        flash("Incorrect PIN.", "error")
        return redirect(url_for("option", action=action))

    if action == "deposit":
        amt = int(request.form.get("amount", 0))
        if amt > 0:
            user_data["balance"] += amt
            log_transaction(current_pin, "Deposit", amt)
            session["last_tx"] = {"type": "Deposit", "amount": amt, "balance": user_data["balance"]}
            flash(f"Successfully deposited {amt}.", "success")
            return redirect(url_for("thankyou"))
            
    elif action == "withdraw":
        amt = int(request.form.get("amount", 0))
        if amt > 0 and amt <= user_data["balance"]:
            user_data["balance"] -= amt
            log_transaction(current_pin, "Withdrawal", -amt)
            session["last_tx"] = {"type": "Withdrawal", "amount": amt, "balance": user_data["balance"]}
            flash(f"Successfully withdrew {amt}.", "success")
            return redirect(url_for("thankyou"))
        else:
            flash("Insufficient balance or invalid amount.", "error")
            
    elif action == "transfer":
        amt = int(request.form.get("amount", 0))
        target_pin = request.form.get("target_pin", "")
        if target_pin in users and target_pin != current_pin and amt > 0 and amt <= user_data["balance"]:
            user_data["balance"] -= amt
            log_transaction(current_pin, f"Transfer to {users[target_pin]['name']}", -amt)
            
            users[target_pin]["balance"] += amt
            log_transaction(target_pin, f"Transfer from {user_data['name']}", amt)
            session["last_tx"] = {"type": "Transfer", "amount": amt, "balance": user_data["balance"]}
            flash("Transfer successful.", "success")
            return redirect(url_for("thankyou"))
        else:
            flash("Invalid target account or insufficient balance.", "error")
            
    elif action == "bill":
        amt = int(request.form.get("amount", 0))
        biller_id = request.form.get("biller_id", "")
        if amt > 0 and amt <= user_data["balance"] and biller_id:
            user_data["balance"] -= amt
            log_transaction(current_pin, f"Bill Payment: {biller_id}", -amt)
            session["last_tx"] = {"type": "Bill Payment", "amount": amt, "balance": user_data["balance"]}
            flash("Bill paid successfully.", "success")
            return redirect(url_for("thankyou"))
        else:
            flash("Insufficient balance or invalid details.", "error")
            
    elif action == "pin":
        old_pin = request.form.get("old_pin", "")
        new_pin = request.form.get("new_pin", "")
        if old_pin == current_pin and len(new_pin) >= 4:
            user_info = users.pop(current_pin)
            users[new_pin] = user_info
            session["pin"] = new_pin
            log_transaction(new_pin, "PIN Changed", 0)
            session["last_tx"] = {"type": "PIN Change", "amount": 0, "balance": user_info["balance"]}
            flash("PIN changed successfully.", "success")
            return redirect(url_for("thankyou"))
        else:
            flash("Incorrect current PIN or invalid new PIN.", "error")

    return redirect(url_for("option", action=action))

@app.route("/thankyou")
def thankyou():
    if "pin" not in session or session["pin"] not in users:
        return redirect(url_for("login"))
    lang = session.get("lang", "en")
    last_tx = session.get("last_tx", None)
    return render_template("thankyou.html", t=translations[lang], last_tx=last_tx)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5001)
