import os
import base64
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

load_dotenv()

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'jfif'}

# Setup Model
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=os.getenv("GOOGLE_API_KEY"))

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def image_to_base64(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode('utf-8')

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    filename = None
    error = None
    
    if request.method == 'POST':
        if 'file' not in request.files:
            return render_template('index.html', error="No file uploaded.")
        
        file = request.files['file']
        
        if file.filename == '':
            return render_template('index.html', error="Please select an image.")
            
        if file and allowed_file(file.filename):
            try:
                # Save File
                filename = secure_filename(file.filename)
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                
                # Get Options
                platform = request.form.get('platform')
                tone = request.form.get('tone')
                
                # --- NEW IMPROVED PROMPT ---
                # We force the AI to be specific and structured.
                prompt_text = f"""
                Act as a viral social media expert. 
                Create a caption for this image for {platform}.
                
                Tone: {tone}.
                
                Rules:
                1. Keep the caption concise (under 3 sentences).
                2. Make the first sentence a "Hook" to grab attention.
                3. Add 3-5 perfectly relevant hashtags at the end.
                4. Use emojis to make it visually appealing.
                5. Do NOT write "Here is a caption" or any intro. Just give me the caption.
                """

                # Call AI
                image_b64 = image_to_base64(filepath)
                message = HumanMessage(
                    content=[
                        {"type": "text", "text": prompt_text},
                        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_b64}"}}
                    ]
                )
                
                response = llm.invoke([message])
                result = response.content
                
            except Exception as e:
                error = f"AI Error: {str(e)}"
        else:
            error = "Invalid file type. Please upload JPG or PNG."

    return render_template('index.html', uploaded_image=filename, result=result, error=error)

@app.route('/clear')
def clear():
    # This route just reloads the home page fresh
    return redirect(url_for('home'))

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(debug=True)