#!/usr/bin/env python3

from flask import Flask, render_template, request, jsonify, send_file, session
import os
import cv2
import base64
import uuid
from werkzeug.utils import secure_filename
from detector import detect_line_crossing
import threading
import json

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'outputs'

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

processing_status = {}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in {'mp4', 'avi', 'mov', 'mkv'}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_video():
    if 'video' not in request.files:
        return jsonify({'error': 'No video file provided'}), 400
    
    file = request.files['video']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file and allowed_file(file.filename):
        job_id = str(uuid.uuid4())
        filename = secure_filename(file.filename)
        file_ext = filename.rsplit('.', 1)[1].lower()
        video_path = os.path.join(app.config['UPLOAD_FOLDER'], f'{job_id}.{file_ext}')
        file.save(video_path)
        
        cap = cv2.VideoCapture(video_path)
        ret, frame = cap.read()
        cap.release()
        
        if not ret:
            return jsonify({'error': 'Could not read video file'}), 400
        
        _, buffer = cv2.imencode('.jpg', frame)
        frame_base64 = base64.b64encode(buffer).decode('utf-8')
        
        session[job_id] = {
            'video_path': video_path,
            'status': 'uploaded'
        }
        
        return jsonify({
            'job_id': job_id,
            'frame': frame_base64,
            'width': frame.shape[1],
            'height': frame.shape[0]
        })
    
    return jsonify({'error': 'Invalid file type'}), 400


@app.route('/process', methods=['POST'])
def process_video():
    data = request.json
    job_id = data.get('job_id')
    points = data.get('points')
    
    if not job_id or not points or len(points) != 2:
        return jsonify({'error': 'Invalid request'}), 400
    
    job_data = session.get(job_id)
    if not job_data:
        return jsonify({'error': 'Job not found'}), 404
    
    video_path = job_data['video_path']
    output_path = os.path.join(app.config['OUTPUT_FOLDER'], f'{job_id}_output.mp4')
    
    line_coords = [(int(points[0]['x']), int(points[0]['y'])), 
                   (int(points[1]['x']), int(points[1]['y']))]
    
    processing_status[job_id] = {
        'status': 'processing',
        'progress': 0,
        'total': 0
    }
    
    def progress_callback(current, total):
        processing_status[job_id]['progress'] = current
        processing_status[job_id]['total'] = total
    
    def process_in_background():
        try:
            results = detect_line_crossing(video_path, output_path, line_coords, progress_callback)
            processing_status[job_id] = {
                'status': 'completed',
                'results': results,
                'output_path': output_path
            }
        except Exception as e:
            processing_status[job_id] = {
                'status': 'error',
                'error': str(e)
            }
    
    thread = threading.Thread(target=process_in_background)
    thread.start()
    
    return jsonify({'message': 'Processing started', 'job_id': job_id})


@app.route('/status/<job_id>')
def get_status(job_id):
    status = processing_status.get(job_id)
    if not status:
        return jsonify({'status': 'not_found'}), 404
    return jsonify(status)


@app.route('/download/<job_id>')
def download_video(job_id):
    status = processing_status.get(job_id)
    if not status or status['status'] != 'completed':
        return jsonify({'error': 'Video not ready'}), 404
    
    output_path = status['output_path']
    if not os.path.exists(output_path):
        return jsonify({'error': 'Output file not found'}), 404
    
    return send_file(output_path, as_attachment=True, download_name=f'result_{job_id}.mp4')


@app.route('/video/<job_id>')
def stream_video(job_id):
    status = processing_status.get(job_id)
    if not status or status['status'] != 'completed':
        return jsonify({'error': 'Video not ready'}), 404
    
    output_path = status['output_path']
    if not os.path.exists(output_path):
        return jsonify({'error': 'Output file not found'}), 404
    
    return send_file(output_path, mimetype='video/mp4')


if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5001))
    app.run(debug=True, host='0.0.0.0', port=port, threaded=True)

