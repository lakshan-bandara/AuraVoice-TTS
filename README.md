# 🎙️ AuraVoice-TTS

![AuraVoice Banner](preview.png)

AuraVoice-TTS is a professional, high-fidelity Text-to-Speech (TTS) engine built for developers and creators. It leverages state-of-the-art **Coqui XTTS v2** technology to provide realistic voice synthesis and high-accuracy **Voice Cloning**—all running locally on your machine without external APIs.

## 🌟 Key Features

- **High Fidelity:** Crystal clear, human-like voice synthesis.
- **Voice Cloning:** Clone any voice using just a 5-10 second audio sample.
- **Multilingual Support:** Supports English, Spanish, French, German, and more.
- **Privacy First:** 100% offline execution. No data leaves your machine.
- **Professional CLI:** Easy-to-use command-line interface for automation.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9 or higher
- [PyTorch](https://pytorch.org/) (CUDA recommended for faster generation)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/lakshan-bandara/AuraVoice-TTS.git
   cd AuraVoice-TTS
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🛠️ Usage

### Standard Text-to-Speech
Generate speech using the default high-quality model.
```bash
python main.py --text "Welcome to the future of voice technology with AuraVoice."
```

### Realistic Voice Cloning
Provide a short reference `.wav` file to clone a specific voice.
```bash
python main.py --text "Hello, I am speaking with your voice." --clone path/to/sample.wav
```

### Custom Output & Language
```bash
python main.py --text "Bonjour tout le monde." --lang fr --output french_greeting.wav
```

---

## 📂 Project Structure

- `main.py`: Entry point for the CLI.
- `tts_engine.py`: Core logic for model loading and generation.
- `requirements.txt`: List of required Python packages.
- `preview.png`: Visual project banner.

---

## 👨‍💻 Developed By

**Lakshan**  
Looking for professional AI and Software development services? Let's connect!

[![WhatsApp](https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white)](https://wa.me/94768855659)

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

*Note: Coqui TTS models may have their own licensing terms (e.g., CPML).*
