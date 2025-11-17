from flask import Flask, render_template, request, send_from_directory
import os
import subprocess

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'video' not in request.files:
        return 'No file part'
    file = request.files['video']
    if file.filename == '':
        return 'No selected file'
    if file:
        filename = file.filename
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        output_filename = 'no_watermark_' + filename
        output_filepath = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)

        # Hapus watermark menggunakan ffmpeg
        command = f"ffmpeg -i {filepath} -vf 'delogo=x=420:y=830:w=50:h=30' {output_filepath}"
        subprocess.run(command, shell=True)

        return f'''
        <h1>Watermark berhasil dihapus!</h1>
        <p>Unduh video Anda <a href="/uploads/{output_filename}">di sini</a>.</p>
        '''

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)
