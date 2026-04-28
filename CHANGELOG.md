# Changelog

All notable changes to Image Enhancer will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2025-04-28

### Added
- 🎉 Initial release of Image Enhancer
- 🤖 AI-powered image enhancement with Real-ESRGAN
- 👤 Face restoration with GFPGAN
- ⚡ Classical mode with OpenCV
- 🖥️ Graphical User Interface (GUI)
- 💻 Command Line Interface (CLI)
- 📁 Batch processing support
- 🎨 Support for multiple image formats (JPG, PNG, BMP, TIFF, WEBP)
- ⚙️ Configuration system with customization support
- 🔧 Advanced processing tools with filters
- 📊 Benchmark utility for performance comparison
- 🚀 Quick launchers for Windows and Linux/Mac
- 🐳 Docker support
- 📚 Comprehensive documentation
- 📝 Contributing guide
- 📜 MIT License

### Features
- **Dual Processing Modes**
  - AI Mode: Real-ESRGAN + GFPGAN for high-quality results
  - Classical Mode: Fast OpenCV-based enhancement

- **User Interfaces**
  - Modern GUI with tkinter (dark theme)
  - CLI with interactive prompts
  - Advanced tool with extended options

- **Image Processing**
  - 4x upscaling
  - Denoising
  - Contrast enhancement (CLAHE)
  - Sharpening
  - Face restoration
  - Color enhancement
  - Deblurring (advanced tool)

- **Developer Tools**
  - Benchmark utility
  - Configuration system
  - Build scripts for executable creation
  - CI/CD with GitHub Actions

### Documentation
- README with installation and usage guide
- CONTRIBUTING.md for contributors
- API documentation in docstrings
- Code examples and tutorials

### Performance
- GPU support (CUDA) for AI mode
- CPU fallback for systems without GPU
- Multi-threaded processing in GUI
- Optimized tile-based processing

### Formats
- Input: JPG, JPEG, PNG, BMP, TIFF, WEBP
- Output: JPG (configurable quality 70-100)

### Platforms
- Windows 10/11
- Linux
- macOS

### Dependencies
- Python 3.8+
- OpenCV
- PyTorch
- Real-ESRGAN
- GFPGAN
- BasicSR

[Unreleased]: https://github.com/belal-allala/image-enhancer/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/belal-allala/image-enhancer/releases/tag/v1.0.0
