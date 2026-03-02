# REAL-TIME BUS SEAT OCCUPANCY DETECTION WITH GPS-BASED AUTOMATED IMAGE CAPTURE

## Project Overview

This project presents a real-time computer vision system for detecting and counting passengers inside a bus using live camera input integrated with simulated GPS-based triggering.

Using Flask for backend deployment, browser-based webcam streaming for live capture, Roboflow object detection API for inference, and Leaflet.js for route visualization, the system simulates an intelligent public transport monitoring framework.

The application captures images manually or automatically, processes them using a deep learning detection model, draws bounding boxes around detected passengers, and logs passenger counts at simulated bus stops across Tamil Nadu.

The framework demonstrates how AI-powered video analytics can be integrated with location-based logic for smart transportation systems.

---

## Objective

To develop a real-time passenger monitoring system that:

- Captures live camera frames from a bus environment  
- Detects and counts passengers using deep learning  
- Simulates GPS-based automatic image capture at bus stops  
- Streams processed images dynamically to a web interface  
- Logs passenger count history for transport analytics  

---

## Methodology

### 1. Live Camera Input

- The browser accesses the system webcam using the MediaDevices API  
- Video is streamed to the frontend interface  
- Frames are captured using an HTML canvas  
- Captured frames are converted to Base64 format  
- Image data is sent to the Flask backend via a POST request  

---

### 2. Backend Processing and Detection

Once the image is received:

- Base64 image is decoded in the Flask backend  
- Image is sent to the Roboflow detection API  
- JSON response containing predictions is received  
- Predictions are filtered for relevant classes:
  - `person`
  - `human`
  - `head`
  - `heads`  
- Bounding boxes are drawn using PIL  
- Passenger count is incremented based on detected objects  
- Processed image is re-encoded into Base64  
- Passenger count and annotated image are returned to frontend  

---

### 3. GPS-Based Bus Stop Simulation

The system simulates bus movement across predefined Tamil Nadu cities:

- Chennai  
- Vellore  
- Coimbatore  
- Madurai  
- Tirunelveli  

Simulation logic includes:

- Stepwise coordinate updates  
- Distance threshold checking to detect stop arrival  
- Automatic image capture when bus reaches a stop  
- Dynamic update of current coordinates and stop name  

This simulates real-time GPS-triggered passenger monitoring.

---

### 4. Interactive Map Visualization

- Implemented using Leaflet.js  
- Displays bus stops as markers  
- Shows live bus position using a custom marker  
- Allows manual movement to specific stops  
- Automatically pans map to current bus location  

This provides spatial visualization of passenger data collection.

---

### 5. Auto-Capture and History Logging

The system supports:

- Manual image capture  
- Auto-capture every 10 seconds  
- GPS-triggered capture at stops  
- Logging of:
  - Stop name  
  - Passenger count  
  - Timestamp  

A scrollable history log maintains passenger analytics over time.

---

## Technologies Used

- Python  
- Flask  
- Requests (API communication)  
- Pillow (PIL)  
- JavaScript  
- HTML  
- Tailwind CSS  
- Leaflet.js  
- Roboflow Object Detection API  

---

## Key Contributions

- Developed a GPS-integrated passenger detection framework  
- Implemented live camera capture with real-time inference  
- Integrated object detection API with Flask backend  
- Designed automated bus stop–based image capture logic  
- Built interactive map-based monitoring interface  
- Implemented passenger count history tracking  

---

## Practical Significance

This framework demonstrates how:

- Computer vision can support public transport management  
- Passenger density can be monitored in real time  
- Location-aware AI systems can automate data collection  
- Smart city infrastructure can integrate GPS and AI  
- Real-time analytics can improve operational efficiency  

The system can support crowd management, transport planning, and safety monitoring.

---

## Future Improvements

- Replace simulated GPS with real GPS hardware integration  
- Deploy a locally hosted YOLO model instead of API-based detection  
- Implement seat-level occupancy detection  
- Add database storage for long-term analytics  
- Integrate dashboard for transport authorities  
- Enable cloud deployment for scalability  

---

## How to Run

1. Clone the repository.  
2. Install required dependencies:
3. Ensure internet connectivity for Roboflow API access.  
4. Run the application:
5. Open the browser and navigate to:
6. Allow camera access and begin monitoring.  

---

## Author

**Dhanush P**  
Integrated M.Tech CSE (Business Analytics)  
Machine Learning and Computer Vision Project  

---