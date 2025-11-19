# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-11-19

### Added
- Initial release of AI Sign Language Translator
- Real-time hand detection using MediaPipe
- ASL alphabet recognition (A-Z)
- Common word gesture recognition (Hello, Thank You, etc.)
- Modern Windows 11 UI with PyQt6
- Live video feed with hand landmark visualization
- Real-time gesture-to-text translation
- Configurable detection and recognition settings
- Manual word and sentence completion
- Undo functionality for corrections
- Export translations to text files
- Snapshot capability for saving frames
- Comprehensive settings dialog
- Rule-based gesture recognition engine
- Support for custom ML models
- Automatic word and sentence timeout completion
- Temporal smoothing for stable recognition
- FPS counter and performance monitoring
- Logging system with file and console output
- Configuration management (YAML-based)
- Windows installer (Inno Setup)
- Portable ZIP package
- Complete documentation (README, User Guide, Training Guide)
- Unit tests for core modules
- Development and build scripts

### Features
- **Detection**
  - Multi-hand detection (up to 4 hands)
  - Adjustable confidence thresholds
  - Real-time landmark tracking
  - Hand feature extraction

- **Recognition**
  - 26 ASL alphabet letters
  - 10 common word gestures
  - Rule-based recognition (default)
  - ML model support (optional)
  - Confidence scoring
  - Gesture history for smoothing

- **Translation**
  - Real-time gesture-to-text
  - Word formation from letters
  - Automatic timeout completion
  - Manual completion controls
  - Undo/redo functionality
  - Export to text files

- **UI/UX**
  - Modern Windows 11 design
  - Resizable video and translation panels
  - Live gesture and confidence display
  - FPS monitoring
  - Settings dialog with 5 tabs
  - About dialog
  - Menu bar with shortcuts
  - Status bar notifications

- **Configuration**
  - Video settings (camera, resolution, FPS)
  - Detection parameters
  - Recognition thresholds
  - Translation timeouts
  - Advanced options (logging, etc.)
  - Import/export configuration

- **Performance**
  - 30 FPS video processing
  - Low latency detection (<50ms)
  - Efficient landmark processing
  - Optimized UI rendering

### Technical
- Python 3.10+ support
- PyQt6 for GUI
- MediaPipe for hand detection
- TensorFlow for ML (optional)
- OpenCV for video processing
- Loguru for logging
- YAML for configuration
- PyInstaller for packaging
- pytest for testing

### Documentation
- Comprehensive README
- Detailed user guide
- ML model training guide
- Contributing guidelines
- API documentation
- Code examples

### Known Issues
- J and Z gestures require motion (not fully implemented)
- Camera selection requires restart
- No real-time sign-to-video translation yet
- Limited to ASL only in initial release

### Notes
- This is the first production-ready release
- Designed specifically for Windows 11
- Focus on accessibility and ease of use
- Extensible architecture for future enhancements

[1.0.0]: https://github.com/coco11211/ai-sign-language-translator/releases/tag/v1.0.0
