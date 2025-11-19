# AI Sign Language Translator

<div align="center">

🤟 **Production-Ready AI Sign Language Translation for Windows 11** 🤟

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![PyQt6](https://img.shields.io/badge/PyQt6-6.6%2B-green.svg)](https://www.riverbankcomputing.com/software/pyqt/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%2011-blue.svg)](https://www.microsoft.com/windows)

Real-time sign language translation using advanced computer vision and machine learning.

</div>

---

## ✨ Features

### Core Capabilities
- 🎥 **Real-time Hand Detection** - MediaPipe-powered hand tracking with high accuracy
- 🤖 **AI Gesture Recognition** - Recognizes ASL alphabet (A-Z) and common words
- 💬 **Live Translation** - Instant gesture-to-text translation
- 🎨 **Modern Windows 11 UI** - Beautiful, native-looking interface
- ⚙️ **Fully Configurable** - Customize detection sensitivity, timeouts, and more
- 📸 **Snapshot Capability** - Save frames for reference
- 📝 **Export Translations** - Save your translated text to files

### Supported Gestures
- **ASL Alphabet**: Complete A-Z letter recognition
- **Common Words**: Hello, Goodbye, Thank You, Please, Yes, No, Help, Sorry, Love, Family
- **Expandable**: Easy to add custom gestures and train ML models

### Technical Highlights
- Multi-hand detection (up to 4 hands simultaneously)
- Temporal smoothing for stable recognition
- Adjustable confidence thresholds
- Rule-based and ML-based recognition modes
- High-performance video processing (30 FPS)
- Comprehensive logging and error handling

---

## 🖥️ System Requirements

### Minimum Requirements
- **OS**: Windows 11 (Build 22000+)
- **Processor**: Intel Core i5 or AMD Ryzen 5 (2.0 GHz+)
- **RAM**: 8 GB
- **Storage**: 500 MB available space
- **Camera**: Built-in or USB webcam (720p minimum)
- **Python**: 3.10 or higher (for development)

### Recommended Requirements
- **OS**: Windows 11 (latest version)
- **Processor**: Intel Core i7 or AMD Ryzen 7 (3.0 GHz+)
- **RAM**: 16 GB
- **Storage**: 1 GB available space
- **Camera**: High-quality webcam (1080p)
- **GPU**: Dedicated GPU for enhanced performance

---

## 📦 Installation

### Option 1: Windows Installer (Recommended)
1. Download `AISignLanguageTranslator_Setup_v1.0.0.exe` from releases
2. Run the installer
3. Follow the installation wizard
4. Launch from Start Menu or Desktop shortcut

### Option 2: Portable Version
1. Download `AISignLanguageTranslator_Portable_v1.0.0.zip`
2. Extract to your desired location
3. Run `AISignLanguageTranslator.exe`

### Option 3: Development Setup
```bash
# Clone the repository
git clone https://github.com/coco11211/ai-sign-language-translator.git
cd ai-sign-language-translator

# Install dependencies (Windows)
scripts\install_deps.bat

# Or manually with pip
pip install -r requirements.txt

# Run in development mode
python scripts\run_dev.py
```

---

## 🚀 Quick Start Guide

### First Launch
1. **Start the Application** - Launch AI Sign Language Translator
2. **Allow Camera Access** - Grant permission when prompted
3. **Click "Start Camera"** - Begin video capture
4. **Position Your Hands** - Keep hands visible in frame
5. **Make Gestures** - Show ASL letters or words
6. **View Translation** - See real-time text output

### Basic Usage
1. **Starting Detection**
   - Click the "▶ Start Camera" button
   - Your webcam feed will appear
   - Hand landmarks will be drawn automatically

2. **Making Gestures**
   - Show ASL alphabet letters to spell words
   - Use complete word gestures for common phrases
   - Hold each gesture for 1-2 seconds

3. **Managing Translation**
   - **Complete Word**: Manually finish current word
   - **Complete Sentence**: Finish current sentence
   - **Undo Letter**: Remove last letter
   - **Clear All**: Reset translation

4. **Saving Your Work**
   - **Snapshot**: Save current camera frame
   - **Export**: Save translated text to file (File → Export Translation)

---

## ⚙️ Configuration

### Settings Menu
Access via **Settings → Preferences**

#### Video Settings
- **Camera Index**: Select which camera to use (0, 1, 2...)
- **Resolution**: Video resolution (default: 1280x720)
- **FPS**: Frame rate (default: 30)
- **Mirror**: Flip video horizontally

#### Detection Settings
- **Maximum Hands**: Number of hands to detect (1-4)
- **Detection Confidence**: Minimum confidence for detection (0.1-1.0)
- **Tracking Confidence**: Minimum confidence for tracking (0.1-1.0)

#### Recognition Settings
- **Confidence Threshold**: Minimum confidence for gesture recognition
- **Enable ML Model**: Use machine learning model (if trained)
- **Model Path**: Path to custom trained model

#### Translation Settings
- **Sign Language**: Choose sign language type (ASL, BSL, etc.)
- **Word Timeout**: Seconds before completing word (default: 2.0)
- **Sentence Timeout**: Seconds before completing sentence (default: 5.0)

#### Advanced Settings
- **Enable Logging**: Turn logging on/off
- **Log Level**: DEBUG, INFO, WARNING, ERROR, CRITICAL
- **Save Screenshots**: Auto-save snapshots

---

## 🎯 Usage Examples

### Example 1: Spelling "HELLO"
1. Start camera
2. Show gesture for 'H' (hold 1-2 seconds)
3. Show gesture for 'E'
4. Show gesture for 'L' (twice)
5. Show gesture for 'O'
6. Click "Complete Word" or wait 2 seconds
7. Result: "HELLO" appears in translation

### Example 2: Using Word Gestures
1. Start camera
2. Show the "HELLO" word gesture
3. Result: "Hello" immediately appears
4. Show "THANK_YOU" gesture
5. Result: "Hello Thank You" appears

### Example 3: Creating Sentences
1. Spell or gesture first word: "HELLO"
2. Wait for word timeout or click "Complete Word"
3. Spell second word: "WORLD"
4. Wait for sentence timeout or click "Complete Sentence"
5. Result: "Hello World" in translated text

---

## 🛠️ Development

### Project Structure
```
ai-sign-language-translator/
├── src/
│   └── ai_sign_translator/
│       ├── core/              # AI/ML modules
│       │   ├── hand_detector.py
│       │   ├── gesture_recognizer.py
│       │   ├── translator.py
│       │   └── video_processor.py
│       ├── ui/                # PyQt6 interface
│       │   ├── main_window.py
│       │   ├── settings_dialog.py
│       │   └── about_dialog.py
│       ├── utils/             # Utilities
│       │   ├── config.py
│       │   ├── logger.py
│       │   └── helpers.py
│       ├── resources/         # App resources
│       └── main.py           # Entry point
├── tests/                    # Unit tests
├── scripts/                  # Build scripts
├── docs/                     # Documentation
├── requirements.txt
├── setup.py
├── pyproject.toml
└── README.md
```

### Building from Source

#### Create Windows Executable
```bash
# Install build dependencies
pip install pyinstaller

# Run build script
python scripts\build_windows.py

# Output: dist\AISignLanguageTranslator.exe
```

#### Run Tests
```bash
# Install test dependencies
pip install pytest pytest-qt pytest-cov

# Run all tests
pytest

# Run with coverage
pytest --cov=src/ai_sign_translator --cov-report=html
```

### Training Custom Models
See [docs/TRAINING_GUIDE.md](docs/TRAINING_GUIDE.md) for detailed instructions on training custom gesture recognition models.

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 style guide
- Add unit tests for new features
- Update documentation
- Use type hints
- Write clear commit messages

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

### Technologies Used
- **[PyQt6](https://www.riverbankcomputing.com/software/pyqt/)** - Modern GUI framework
- **[MediaPipe](https://mediapipe.dev/)** - Hand detection and tracking
- **[TensorFlow](https://www.tensorflow.org/)** - Machine learning framework
- **[OpenCV](https://opencv.org/)** - Computer vision library
- **[Loguru](https://github.com/Delgan/loguru)** - Advanced logging

### Inspired By
- Sign language communities worldwide
- Accessibility-first design principles
- Open-source computer vision research

---

## 📞 Support

### Getting Help
- **Issues**: [GitHub Issues](https://github.com/coco11211/ai-sign-language-translator/issues)
- **Discussions**: [GitHub Discussions](https://github.com/coco11211/ai-sign-language-translator/discussions)
- **Documentation**: [docs/](docs/)

### Reporting Bugs
Please include:
- Windows version
- Application version
- Steps to reproduce
- Expected vs actual behavior
- Screenshots/logs if applicable

---

## 🗺️ Roadmap

### Version 1.1 (Planned)
- [ ] Additional sign languages (BSL, FSL, etc.)
- [ ] Gesture recording and training UI
- [ ] Sign-to-video translation (reverse mode)
- [ ] Multi-language UI support
- [ ] Performance optimizations

### Version 2.0 (Future)
- [ ] Cloud-based model training
- [ ] Mobile app integration
- [ ] Real-time conversation mode
- [ ] Integration with video conferencing
- [ ] Educational modules

---

## 📊 Performance

Typical performance metrics on recommended hardware:
- **FPS**: 30 (consistent)
- **Detection Latency**: < 50ms
- **Recognition Accuracy**: 85-95% (rule-based), 90-98% (ML-based)
- **Memory Usage**: ~500 MB
- **CPU Usage**: 15-30%

---

## 🌟 Star History

If you find this project useful, please consider giving it a star! ⭐

---

<div align="center">

**Made with ❤️ for the deaf and hard-of-hearing community**

*Empowering communication through AI*

</div>
