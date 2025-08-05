# Universal Language Translator

A powerful Python desktop application that provides real-time translation between 100+ languages using Google Translate API. Features both a modern GUI interface and command-line mode.

## 🌟 Features

- **100+ Languages**: Supports all major world languages including English, Spanish, French, German, Chinese, Japanese, Arabic, Hindi, and many more
- **Modern GUI**: Clean, intuitive interface built with tkinter
- **Auto Language Detection**: Automatically detects source language
- **Real-time Translation**: Fast, accurate translations powered by Google Translate
- **Language Swapping**: Quick swap between source and target languages
- **Copy to Clipboard**: One-click copying of translations
- **Console Mode**: Command-line interface for terminal users
- **Batch Translation**: Translate multiple texts programmatically

## 📸 Screenshots

![Translator GUI](docs/images/translator-gui.png)

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- Internet connection (for Google Translate API)

### Installation

1. **Clone or download this repository**
   ```bash
   git clone https://github.com/yourusername/language-translator.git
   cd language-translator
   ```

2. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python translator.py
   ```

### Console Mode

For command-line usage:
```bash
python translator.py --console
```

## 🎯 Usage

### GUI Mode
1. Launch the application by running `python translator.py`
2. Select source and target languages from the dropdown menus
3. Enter text in the input area
4. Click "Translate" or press Ctrl+Enter
5. Use additional features:
   - **Detect Language**: Automatically detect the source language
   - **Swap Languages**: Quick swap between source and target
   - **Copy Translation**: Copy result to clipboard
   - **Clear All**: Clear both input and output areas

### Programmatic Usage

```python
from translator import EnhancedTranslator

# Initialize translator
translator = EnhancedTranslator()

# Simple translation
result = translator.translate_text("Hello world", target_lang='es')
print(result['translated_text'])  # Output: "Hola mundo"

# Language detection
detection = translator.detect_language("Bonjour le monde")
print(detection['language_name'])  # Output: "French"

# Batch translation
texts = ["Hello", "Goodbye", "Thank you"]
results = translator.translate_batch(texts, target_lang='fr')
for result in results:
    print(result['translated_text'])
```

## 🌍 Supported Languages

The translator supports all languages available in Google Translate, including:

**Major Languages:**
- English (en), Spanish (es), French (fr), German (de)
- Chinese Simplified (zh-cn), Chinese Traditional (zh-tw)
- Japanese (ja), Korean (ko), Arabic (ar)
- Hindi (hi), Portuguese (pt), Italian (it)
- Russian (ru), Dutch (nl), Polish (pl)

**And 90+ more languages including:**
- African languages: Swahili, Yoruba, Zulu, Afrikaans
- European languages: Norwegian, Swedish, Danish, Finnish
- Asian languages: Thai, Vietnamese, Malay, Indonesian
- Native American languages: Cherokee, Hawaiian
- Regional variants and dialects

## 🛠️ Technical Details

### Architecture
- **GUI Framework**: tkinter (cross-platform)
- **Translation Engine**: Google Translate API via googletrans library
- **Threading**: Non-blocking UI with background translation processing
- **Error Handling**: Comprehensive error handling for network and API issues

### Key Components
1. **LanguageTranslator**: Main GUI application class
2. **EnhancedTranslator**: Core translation functionality
3. **Threading Support**: Prevents UI freezing during translation
4. **Language Detection**: Automatic source language identification
5. **Batch Processing**: Handle multiple translations efficiently

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Troubleshooting

### Common Issues

1. **Translation fails**: Check your internet connection
2. **Package installation errors**: Try upgrading pip: `pip install --upgrade pip`
3. **GUI doesn't appear**: Ensure tkinter is installed: `python -m tkinter`

### Dependencies Issues

If you encounter issues with the googletrans library, try:
```bash
pip uninstall googletrans
pip install googletrans==3.1.0a0
```

## 📞 Support

If you encounter any issues or have questions:
1. Check the [Issues](https://github.com/yourusername/language-translator/issues) page
2. Create a new issue with detailed information
3. Include your Python version and operating system

## 🙏 Acknowledgments

- Google Translate for providing the translation API
- The Python community for excellent libraries
- Contributors and users who provide feedback

---

**Made with ❤️ by [Your Name]**

[⬆ Back to top](#universal-language-translator)
