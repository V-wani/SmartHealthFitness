"""
app.py
Firebase Auth + Firestore + Storage integration with Flask.
Path: SmartHealthFitness/app.py
"""
from flask_caching import Cache
from flask_login import login_required, current_user, logout_user, UserMixin, login_user, LoginManager
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
import firebase_admin
from firebase_admin import credentials, auth as firebase_auth, firestore, storage
from datetime import datetime
import os
import requests
import re

# ---------- CONFIG ----------
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SESSION_SECRET', 'dev-secret-key')
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # 10 MB

# ---------- CACHE CONFIG ----------
cache = Cache(app, config={'CACHE_TYPE': 'simple'})

# ---------- FIREBASE ADMIN INIT ----------
cred = credentials.Certificate("firebase_key.json")
firebase_admin.initialize_app(cred, {
    'storageBucket': 'smarthealthfitness-ca3e5.appspot.com'
})
fire_db = firestore.client()
bucket = storage.bucket()

# ---------- FLASK LOGIN CONFIG ----------
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.session_protection = "strong"
login_manager.login_view = 'login'

# ---------- DISABLE PAGE CACHING ----------
@app.after_request
def add_header(response):
    """Disable caching globally to keep session accurate."""
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '-1'
    return response

# ---------- USER MODEL ----------
class User(UserMixin):
    def __init__(self, uid, name, email, role='patient'):
        self.id = uid
        self.name = name
        self.email = email
        self.role = role

@login_manager.user_loader
def load_user(uid):
    try:
        doc = fire_db.collection('users').document(uid).get()
        if doc.exists:
            data = doc.to_dict()
            return User(uid=uid, name=data.get('name', ''), email=data.get('email', ''), role=data.get('role', 'patient'))
    except Exception as e:
        print("User load error:", e)
    return None

# ---------- ROUTES ----------
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/awareness')
def awareness():
    return render_template('awareness.html')

@app.route('/yoga')
def yoga():
    return render_template('yoga.html')

@app.route('/gym')
def gym():
    return render_template('gym.html')

@app.route('/calculators')
def calculators():
    return render_template('calculators.html')

@app.route('/diet-bot')
def diet_bot():
    return render_template('diet_bot.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/register')
def register():
    return render_template('register.html')

# ---------- REGISTER USER ----------
@app.route('/register', methods=['POST'])
def register_user():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'status': 'error', 'message': 'No data received'}), 400

        name, email, password = data.get('name'), data.get('email'), data.get('password')
        role = data.get('role', 'patient')
        if not all([name, email, password]):
            return jsonify({'status': 'error', 'message': 'Missing fields'}), 400

        user_record = firebase_auth.create_user(email=email, password=password, display_name=name)
        uid = user_record.uid

        user_doc = {'name': name, 'email': email, 'role': role, 'created_at': firestore.SERVER_TIMESTAMP}
        fire_db.collection('users').document(uid).set(user_doc)

        print(f"✅ New {role}: {name} ({email}) [UID: {uid}]")
        return jsonify({'status': 'success', 'message': 'Registration successful!'}), 200
    except Exception as e:
        print("⚠️ Registration error:", e)
        return jsonify({'status': 'error', 'message': str(e)}), 500

# ---------- LOGIN ----------
@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/sessionLogin', methods=['POST'])
def session_login():
    try:
        data = request.get_json()
        id_token = data.get('idToken')
        if not id_token:
            return jsonify({'status': 'error', 'message': 'Missing idToken'}), 400

        decoded = firebase_auth.verify_id_token(id_token)
        uid = decoded.get('uid')
        fb_user = firebase_auth.get_user(uid)
        email = fb_user.email
        name = fb_user.display_name or email.split('@')[0]

        user = User(uid, name, email)
        login_user(user, remember=True)

        return jsonify({'status': 'success', 'message': 'Logged in successfully!'}), 200
    except Exception as e:
        print("Login error:", e)
        return jsonify({'status': 'error', 'message': str(e)}), 400

# ---------- LOGOUT ----------
@app.route('/logout', methods=['GET'])
@login_required
def logout():
    """Completely logs out user — clears Flask-Login, Firebase, and browser session."""
    try:
        # Flask-Login logout
        logout_user()

        # Manual session cleanup
        session.pop('_user_id', None)
        session.pop('_fresh', None)
        session.clear()

        # Optional: Firebase sign-out client-side handled by JS normally
        flash("✅ You’ve been logged out successfully.", "info")
        print("✅ User logged out and session fully cleared.")

        # Cache prevention headers
        response = redirect(url_for('home'))
        response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
        response.headers['Pragma'] = 'no-cache'
        response.headers['Expires'] = '-1'
        return response

    except Exception as e:
        print("❌ Logout error:", e)
        flash("Logout failed, please try again.", "danger")
        return redirect(url_for('profile'))


# ---------- PROFILE ----------
@app.route('/profile')
@login_required
def profile():
    try:
        uid = current_user.id
        query = fire_db.collection('prescriptions').where('user', '==', uid)\
            .order_by('uploaded_at', direction=firestore.Query.DESCENDING).stream()
        files = [doc.to_dict() for doc in query]
    except Exception as e:
        print("Profile load error:", e)
        files = []
    return render_template('profile.html', user=current_user, files=files)

# ---------- UPDATE PROFILE ----------
@app.route('/update_profile', methods=['POST'])
@login_required
def update_profile():
    try:
        uid = current_user.id
        fire_db.collection('users').document(uid).update({
            'username': request.form.get('username'),
            'name': request.form.get('name'),
            'phone': request.form.get('phone'),
            'gender': request.form.get('gender'),
            'state': request.form.get('state')
        })
        flash('Profile updated successfully!', 'success')
    except Exception as e:
        flash(f'Error updating profile: {e}', 'danger')
    return redirect(url_for('profile'))

# ---------- UPLOAD PRESCRIPTION ----------
@app.route('/upload_prescription', methods=['POST'])
@login_required
def upload_prescription():
    try:
        # Get title, description, and file
        title = request.form.get('title', 'Untitled File')
        desc = request.form.get('description', '')
        file = request.files.get('file')

        # Validation
        if not file or file.filename.strip() == '':
            flash('No file selected.', 'danger')
            return redirect(url_for('profile'))

        filename = secure_filename(file.filename)
        uid = current_user.id
        path = f'prescriptions/{uid}/{datetime.utcnow().strftime("%Y%m%d_%H%M%S")}_{filename}'

        # Upload to Firebase Storage
        blob = bucket.blob(path)
        blob.upload_from_file(file.stream, content_type=file.mimetype)
        blob.make_public()

        # Store metadata in Firestore
        fire_db.collection('prescriptions').add({
            'user': uid,
            'title': title,
            'file_name': filename,
            'description': desc,
            'url': blob.public_url,
            'uploaded_at': firestore.SERVER_TIMESTAMP
        })

        flash('Prescription uploaded successfully!', 'success')
    except Exception as e:
        print("Upload error:", e)
        flash(f'Upload failed: {e}', 'danger')
    return redirect(url_for('profile'))


# ---------- DIET PLAN API ----------
@app.route('/api/diet-plan', methods=['POST'])
def diet_plan():
    """Generate a rule-based diet plan based on provided input (no AI)."""
    try:
        data = request.get_json()
        
        # Extract and validate inputs
        height = float(data.get('height', 0))
        weight = float(data.get('weight', 0))
        age = int(data.get('age', 0))
        gender = data.get('gender', 'male').lower()
        goal = data.get('goal', 'maintain')
        food_pref = data.get('food_pref', 'veg')  # veg/non-veg/vegan
        budget = int(data.get('budget', 0)) if data.get('budget') else None
        allergy = data.get('allergy', "").lower()  # optional
        
        if not all([height, weight, age, gender, goal, food_pref]):
            return jsonify({'error': 'Missing required fields'}), 400
        
        # 1️⃣ BMR Calculation
        if gender == 'male':
            bmr = 88.36 + (13.4 * weight) + (4.8 * height) - (5.7 * age)
        else:
            bmr = 447.6 + (9.2 * weight) + (3.1 * height) - (4.3 * age)

        # 2️⃣ Adjust for goal
        if goal == 'lose':
            calories = bmr - 300
            goal_text = "Fat Loss"
        elif goal == 'gain':
            calories = bmr + 500
            goal_text = "Muscle Gain"
        else:
            calories = bmr
            goal_text = "Maintenance"

        # 3️⃣ Meal Templates
        if food_pref == 'veg':
            breakfast = "Oats with milk, nuts, and seeds"
            lunch = "Rajma + brown rice + salad"
            dinner = "Paneer tikka + roti + veg soup"
        elif food_pref == 'vegan':
            breakfast = "Soy milk smoothie + peanut butter toast"
            lunch = "Tofu stir fry + brown rice"
            dinner = "Lentil soup + avocado salad"
        else:  # non-veg
            breakfast = "Boiled eggs + oats + fruit"
            lunch = "Grilled chicken + quinoa + veggies"
            dinner = "Fish curry + sautéed greens"

        # 4️⃣ Allergy check
        if "milk" in allergy or "dairy" in allergy:
            breakfast = breakfast.replace("milk", "soy milk").replace("paneer", "tofu")
            dinner = dinner.replace("paneer", "tofu")

        # 5️⃣ Budget check
        budget_note = ""
        if budget:
            if budget < 150:
                breakfast = "Banana + peanut butter + soaked chana"
                lunch = "Khichdi with vegetables"
                dinner = "Dal + roti + salad"
                budget_note = "💰 *Low-budget plan applied!*"
            else:
                budget_note = "🛍 Budget high enough for full protein-rich meals."

        # 6️⃣ Final Diet Plan
        plan = f"""
🍽 **Your Custom {goal_text} Diet Plan ({food_pref.capitalize()})**

🔥 **Daily Calories:** {int(calories)} kcal

🥣 **Breakfast:**
{breakfast}

🍱 **Lunch:**
{lunch}

🍲 **Dinner:**
{dinner}

💧 **Hydration:**
Drink at least 2–3 liters of water daily.

{budget_note}
"""

        return jsonify({"plan": plan}), 200

    except Exception as e:
        print("❌ Diet Plan Generation Error:", e)
        return jsonify({'error': 'Server error while generating plan'}), 500




# ---------- START ----------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
