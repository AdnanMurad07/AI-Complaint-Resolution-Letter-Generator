# AI Complaint Resolution Letter Generator

A modern web application that generates professional complaint resolution letters using Google's Gemini AI.

## Features

- 🎨 **Modern UI**: Beautiful, responsive design with gradient backgrounds and smooth animations
- 🤖 **AI-Powered**: Uses Google's Gemini AI to generate professional letters
- 📱 **Mobile-Friendly**: Responsive design that works on all devices
- 📥 **Download Support**: Download generated letters as text files
- ⚡ **Fast**: Lightweight and fast loading

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Make sure you have your Google AI API key configured in `utils.py`

## Usage

1. Start the Flask server:
```bash
python app_flask.py
```

2. Open your browser and navigate to `http://localhost:5000`

3. Fill in the form:
   - **Customer Name**: The name of the customer who filed the complaint
   - **Company Name**: Your company's name
   - **Complaint Details**: Description of the customer's complaint
   - **Resolution Provided**: What resolution or compensation was offered

4. Click "Generate Letter" to create a professional resolution letter

5. Download the letter as a text file using the download button

## File Structure

- `index.html` - The main web interface
- `app_flask.py` - Flask backend server
- `utils.py` - AI integration with Google Gemini
- `requirements.txt` - Python dependencies

## API Endpoints

- `GET /` - Serves the main HTML page
- `POST /generate-letter` - Generates a resolution letter

## Technologies Used

- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Backend**: Flask (Python)
- **AI**: Google Gemini API
- **Styling**: Custom CSS with gradients and animations
- **Icons**: Font Awesome

## Screenshots

The application features:
- Clean, modern design with purple gradient theme
- Responsive form layout
- Loading animations
- Success/error message handling
- Download functionality
- Mobile-optimized interface
