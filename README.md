# 🚀 Viral Post Generator

**Viral Post Generator** is an AI-powered content tool that turns your photos into engagement-ready social media posts. Using **Google's Gemini 2.5 Flash** multimodal capabilities, it analyzes your uploaded images and writes perfectly tailored captions for Instagram, LinkedIn, Twitter, and TikTok.

## 🌟 Key Features
* **Multimodal Analysis:** The AI "sees" your image to write relevant context (e.g., noticing a sunset or a coding screen).
* **Platform Specific:** Generates professional text for LinkedIn, short witty hooks for Twitter, and hashtag-heavy captions for Instagram.
* **Tone Control:** Choose from 6 different personalities, including *Sarcastic*, *Inspirational*, and *Professional*.
* **Instant Hashtags:** Automatically generates relevant, high-traffic hashtags based on visual content.

## 🛠️ Tech Stack
* **Backend:** Python (Flask)
* **AI Engine:** LangChain + Google Gemini 2.5 Flash
* **Frontend:** HTML5, CSS3 (Glassmorphism), JavaScript (Marked.js for formatting)

## 📦 How to Run
1. Clone the repo
2. `pip install -r requirements.txt`
3. Add `GOOGLE_API_KEY` to your `.env` file
4. Run `python app.py`