from flask import Flask, render_template, request, redirect, url_for, flash
import os
from werkzeug.utils import secure_filename
import cv2
import numpy as np
from PIL import Image
import io

app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), '..', 'templates'), static_folder=os.path.join(os.path.dirname(__file__), '..', 'static'))
app.config['SECRET_KEY'] = 'crop-disease-prediction-secret-key'
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), '..', 'static', 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Mock disease database (will be replaced with actual model)
DISEASES = {
    'rice': {
        'bacterial_blight': {
            'name': 'Bacterial Blight',
            'name_hi': 'बैक्टीरियल ब्लाइट',
            'symptoms': ['Water-soaked lesions', 'Yellow halos', 'Dark streaks'],
            'treatment': {
                'organic': 'Neem oil spray (5ml per liter water) every 7 days',
                'chemical': 'Copper oxychloride 50% WP (3g per liter water)',
                'ipm': 'Remove infected leaves, improve drainage, apply Trichoderma'
            },
            'confidence': 0.92
        },
        'blast': {
            'name': 'Blast Disease',
            'name_hi': 'ब्लास्ट रोग',
            'symptoms': ['Diamond-shaped lesions', 'White centers', 'Brown borders'],
            'treatment': {
                'organic': 'Chili-garlic extract spray',
                'chemical': 'Tricyclazole 75% WP',
                'ipm': 'Balanced fertilization, avoid excessive nitrogen'
            },
            'confidence': 0.88
        }
    },
    'wheat': {
        'rust': {
            'name': 'Wheat Rust',
            'name_hi': 'गेहूं का रस्ट',
            'symptoms': ['Orange pustules', 'Yellowing leaves'],
            'treatment': {
                'organic': 'Sulfur dust application',
                'chemical': 'Propiconazole fungicide',
                'ipm': 'Resistant varieties, crop rotation'
            },
            'confidence': 0.85
        }
    },
    'tomato': {
        'late_blight': {
            'name': 'Late Blight',
            'name_hi': 'लेट ब्लाइट',
            'symptoms': ['Dark lesions', 'White mold', 'Rotten fruit'],
            'treatment': {
                'organic': 'Copper-based fungicide',
                'chemical': 'Mancozeb 75% WP',
                'ipm': 'Improve air circulation, avoid overhead watering'
            },
            'confidence': 0.90
        }
    }
}

def allowed_file(filename):
    """Check if file has allowed extension"""
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def preprocess_image(image_path):
    """Basic image preprocessing for disease detection"""
    try:
        # Read image
        image = cv2.imread(image_path)
        if image is None:
            return None

        # Resize to standard size
        image = cv2.resize(image, (224, 224))

        # Convert to RGB
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        return image
    except Exception as e:
        print(f"Error preprocessing image: {e}")
        return None

def mock_predict_disease(image):
    """Mock disease prediction - replace with actual ML model"""
    # Simple mock logic based on image characteristics
    # In real implementation, this would use a trained CNN model

    # For demo purposes, randomly select a crop and disease
    import random
    crop = random.choice(list(DISEASES.keys()))
    disease_key = random.choice(list(DISEASES[crop].keys()))
    disease_info = DISEASES[crop][disease_key]

    return {
        'crop': crop,
        'disease': disease_key,
        'info': disease_info,
        'image_path': None  # Will be set after saving
    }

@app.route('/')
def home():
    """Home page with upload options"""
    return render_template('home.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    """Handle image upload and disease prediction"""
    if request.method == 'POST':
        # Check if file was uploaded
        if 'file' not in request.files:
            flash('No file selected', 'error')
            return redirect(request.url)

        file = request.files['file']
        if file.filename == '':
            flash('No file selected', 'error')
            return redirect(request.url)

        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            # Preprocess and predict
            processed_image = preprocess_image(filepath)
            if processed_image is None:
                flash('Error processing image', 'error')
                return redirect(request.url)

            # Mock prediction (replace with actual model)
            result = mock_predict_disease(processed_image)
            result['image_path'] = filename

            return render_template('result.html', result=result)

        else:
            flash('Invalid file type. Please upload PNG, JPG, JPEG, or GIF', 'error')
            return redirect(request.url)

    return render_template('upload.html')

@app.route('/about')
def about():
    """About page with project information"""
    return render_template('about.html')

@app.route('/crops')
def crops():
    """List of supported crops"""
    return render_template('crops.html', crops=DISEASES.keys())

@app.route('/crop/<crop_name>')
def crop_info(crop_name):
    """Information about specific crop diseases"""
    if crop_name in DISEASES:
        return render_template('crop_info.html', crop=crop_name, diseases=DISEASES[crop_name])
    else:
        flash('Crop not found', 'error')
        return redirect(url_for('crops'))

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
