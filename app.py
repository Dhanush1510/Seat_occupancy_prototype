import os
import requests
import json
from flask import Flask, render_template, request, jsonify
from PIL import Image, ImageDraw
import io
import base64

# Roboflow API Info
API_KEY = "9rDl2wiSAtO7u1bS9oeR"
MODEL_ID = "-_-uoo19/1"
UPLOAD_URL = f"https://detect.roboflow.com/{MODEL_ID}?api_key={API_KEY}"

# Classes to detect
DETECT_CLASSES = ['person', 'human', 'head', 'heads']

# Flask app setup
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads/'

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def process_image(image_data):
    """ Process the image with Roboflow API and draw bounding boxes """
    try:
        # Decode base64 image data
        image_bytes = base64.b64decode(image_data.split(',')[1])
        image_file = io.BytesIO(image_bytes)

        # Send to Roboflow API
        files = {"file": ("image.jpg", image_file, "image/jpeg")}
        response = requests.post(UPLOAD_URL, files=files)
        response.raise_for_status()
        result = response.json()

        # Open image for drawing
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        draw = ImageDraw.Draw(image)

        passenger_count = 0

        # Draw bounding boxes
        for prediction in result.get('predictions', []):
            if prediction['class'] in DETECT_CLASSES:
                passenger_count += 1
                x = prediction['x']
                y = prediction['y']
                w = prediction['width']
                h = prediction['height']
                x0, y0, x1, y1 = x - w / 2, y - h / 2, x + w / 2, y + h / 2
                draw.rectangle([x0, y0, x1, y1], outline="red", width=3)
                draw.text((x0, y0 - 10), prediction['class'], fill="red")

        # Convert processed image to base64 for display
        buffered = io.BytesIO()
        image.save(buffered, format="JPEG")
        img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")

        return passenger_count, f"data:image/jpeg;base64,{img_str}"

    except requests.RequestException as e:
        return 0, f"Error: Failed to send request: {e}"
    except json.JSONDecodeError:
        return 0, "Error: Invalid JSON response from server."
    except Exception as e:
        return 0, f"Error: {str(e)}"

@app.route('/')
def index():
    """ Render the main page """
    return render_template('index.html')

@app.route('/process_image', methods=['POST'])
def process_image_route():
    """ Handle image processing """
    data = request.json
    if not data or 'image' not in data:
        return jsonify({'error': 'No image data provided'}), 400

    image_data = data['image']
    passenger_count, result = process_image(image_data)

    if isinstance(result, str) and result.startswith("Error"):
        return jsonify({'error': result}), 500

    return jsonify({
        'passenger_count': passenger_count,
        'processed_image': result
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)