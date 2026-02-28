<div align="center">

# 🧠 Image Recognition System

<p align="center">
  <strong>AI-powered image classification web app that identifies objects in real-time</strong>
</p>

<p align="center">
  Upload any image → Get instant predictions powered by <b>EfficientNetV2S</b> (83.9% accuracy, 1,000 categories)
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/TensorFlow-2.15+-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow" />
  <img src="https://img.shields.io/badge/Flask-3.0+-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask" />
  <img src="https://img.shields.io/badge/OpenCV-4.9+-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" alt="OpenCV" />
</p>

<p align="center">
  <a href="#-features">Features</a> •
  <a href="#-demo">Demo</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-api-reference">API</a> •
  <a href="#-tech-stack">Tech Stack</a> •
  <a href="#-contributing">Contributing</a>
</p>

</div>

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🖱️ **Drag & Drop Upload** | Simply drag an image or click to browse — no forms needed |
| ⚡ **Real-Time Predictions** | Get results in milliseconds with confidence scores |
| 🎯 **83.9% Accuracy** | Powered by EfficientNetV2S — one of the most accurate models available |
| 🏷️ **1,000 Categories** | Recognizes animals, vehicles, food, electronics, furniture, and more |
| 🌙 **Dark-Themed UI** | Beautiful, modern dark interface that's easy on the eyes |
| 📱 **Fully Responsive** | Works seamlessly on desktop, tablet, and mobile |
| 🔌 **REST API** | `POST /predict` returns JSON — easy to integrate with other apps |
| ⏱️ **Inference Timer** | See exactly how fast the AI processes your image |

---

## 🎬 Demo

<div align="center">

> Upload an image → AI analyzes it → Get a prediction like **"This is a Golden Retriever"** with **94.2% confidence**

</div>

### How It Works

```
📷 Upload Image  →  🔧 Preprocess (OpenCV)  →  🧠 Classify (EfficientNetV2S)  →  📊 Display Result
```

1. **Upload** — Drag & drop or click to select an image (PNG, JPG, JPEG, GIF, BMP, WEBP)
2. **Preprocess** — OpenCV resizes & normalizes the image to 384×384 pixels
3. **Classify** — EfficientNetV2S analyzes the image across 1,000 trained categories
4. **Result** — A clean, human-readable prediction with confidence percentage

---

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/image-recognition-system.git
cd image-recognition-system
```

### 2️⃣ Create a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Run the server

```bash
python app.py
```

### 5️⃣ Open in browser

```
🌐 http://localhost:5000
```

> 💡 **Note:** The first run downloads EfficientNetV2S weights (~88 MB). Subsequent runs start instantly.

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| 🧠 **AI Model** | EfficientNetV2S (Keras) | Image classification with 83.9% top-1 accuracy |
| 🖼️ **Image Processing** | OpenCV | Loading, resizing, color conversion |
| 🐍 **Backend** | Flask | REST API, file handling, routing |
| 🎨 **Frontend** | HTML5 / CSS3 / JavaScript | Drag & drop UI, real-time rendering |
| 📦 **ML Framework** | TensorFlow 2.x | Model inference engine |

---

## 📁 Project Structure

```
image-recognition-system/
│
├── 📄 app.py                  # Flask application & routes
├── ⚙️ config.py               # Centralized configuration
├── 🔧 utils.py                # Image preprocessing (OpenCV)
├── 📋 requirements.txt        # Python dependencies
├── 📝 .env.example            # Environment variable template
├── 🚫 .gitignore              # Git ignore rules
├── 📖 README.md               # You are here!
│
├── 🧠 models/
│   ├── __init__.py
│   └── classifier.py          # EfficientNetV2S wrapper (singleton)
│
├── 🎨 static/
│   ├── css/
│   │   └── style.css           # Dark-theme UI styles
│   ├── js/
│   │   └── app.js              # Client-side upload & rendering
│   └── uploads/                # Uploaded images (git-ignored)
│
└── 📄 templates/
    └── index.html              # Jinja2 HTML template
```

---

## 🔌 API Reference

### `POST /predict`

Upload an image and receive a classification result.

**Request** — `multipart/form-data` with a `file` field:

```bash
curl -X POST http://localhost:5000/predict \
     -F "file=@photo.jpg"
```

**✅ Success Response** (`200`):

```json
{
  "success": true,
  "label": "Golden Retriever",
  "confidence": 94.2,
  "summary": "This is a Golden Retriever",
  "image_url": "/static/uploads/abc123.jpg",
  "inference_time_ms": 145.2
}
```

**❌ Error Response** (`400`):

```json
{
  "success": false,
  "error": "No file uploaded."
}
```

### `GET /health`

Health check endpoint.

```json
{ "status": "ok" }
```

---

## ⚙️ Configuration

All settings live in `config.py` and can be overridden with environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `FLASK_DEBUG` | `True` | Enable Flask debug mode |
| `FLASK_HOST` | `0.0.0.0` | Server bind address |
| `FLASK_PORT` | `5000` | Server port number |
| `SECRET_KEY` | *(set internally)* | Flask secret key |

Copy `.env.example` to `.env` and customize as needed:

```bash
cp .env.example .env
```

---

## 🤖 About the Model

| Property | Value |
|----------|-------|
| **Architecture** | EfficientNetV2S |
| **Pre-trained on** | ImageNet (1.2M images) |
| **Categories** | 1,000 object classes |
| **Top-1 Accuracy** | 83.9% |
| **Input Size** | 384 × 384 pixels |
| **Parameters** | ~21.5M |

EfficientNetV2S uses a combination of Fused-MBConv and MBConv blocks with progressive learning, achieving state-of-the-art accuracy while being significantly faster to train and infer than previous models.

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. 🍴 **Fork** the repository
2. 🌿 **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. 💾 **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. 📤 **Push** to the branch (`git push origin feature/amazing-feature`)
5. 🔃 **Open** a Pull Request

---

## 📜 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [TensorFlow](https://www.tensorflow.org/) — Machine learning framework
- [Keras](https://keras.io/) — High-level neural network API
- [OpenCV](https://opencv.org/) — Computer vision library
- [Flask](https://flask.palletsprojects.com/) — Lightweight web framework
- [ImageNet](https://www.image-net.org/) — Large visual database for training

---

<div align="center">

**⭐ If you found this project useful, please give it a star! ⭐**

Made with ❤️ using Python, TensorFlow & Flask

</div>
