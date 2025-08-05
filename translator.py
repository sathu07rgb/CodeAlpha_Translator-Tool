import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from googletrans import Translator, LANGUAGES
import threading
import pyperclip
import json

class LanguageTranslator:
    def __init__(self, root):
        self.root = root
        self.translator = Translator()
        self.setup_ui()

    def setup_ui(self):
        """Setup the user interface"""
        # Configure main window
        self.root.title("Universal Language Translator")
        self.root.geometry("900x650")
        self.root.configure(bg='#f0f0f0')
        self.root.resizable(True, True)

        # Create main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights for responsiveness
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        main_frame.rowconfigure(4, weight=1)

        # Title
        title_label = ttk.Label(main_frame, text="Universal Language Translator", 
                               font=('Arial', 20, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))

        # Language selection frame
        lang_frame = ttk.LabelFrame(main_frame, text="Language Selection", padding="10")
        lang_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        lang_frame.columnconfigure(1, weight=1)
        lang_frame.columnconfigure(3, weight=1)

        # Source language
        ttk.Label(lang_frame, text="From:").grid(row=0, column=0, padx=(0, 5))
        self.source_lang = ttk.Combobox(lang_frame, width=20, state="readonly")
        self.source_lang.grid(row=0, column=1, padx=(0, 20), sticky=(tk.W, tk.E))

        # Swap button
        swap_btn = ttk.Button(lang_frame, text="⇄", width=3, command=self.swap_languages)
        swap_btn.grid(row=0, column=2, padx=5)

        # Target language
        ttk.Label(lang_frame, text="To:").grid(row=0, column=3, padx=(20, 5))
        self.target_lang = ttk.Combobox(lang_frame, width=20, state="readonly")
        self.target_lang.grid(row=0, column=4, sticky=(tk.W, tk.E))

        # Input text frame
        input_frame = ttk.LabelFrame(main_frame, text="Input Text", padding="10")
        input_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        input_frame.columnconfigure(0, weight=1)
        input_frame.rowconfigure(0, weight=1)

        # Input text area
        self.input_text = scrolledtext.ScrolledText(input_frame, height=8, wrap=tk.WORD,
                                                   font=('Arial', 11))
        self.input_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Control buttons frame
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=3, column=0, columnspan=3, pady=10)

        # Buttons
        translate_btn = ttk.Button(control_frame, text="Translate", 
                                 command=self.translate_text, style='Accent.TButton')
        translate_btn.pack(side=tk.LEFT, padx=(0, 10))

        clear_btn = ttk.Button(control_frame, text="Clear All", command=self.clear_all)
        clear_btn.pack(side=tk.LEFT, padx=(0, 10))

        copy_btn = ttk.Button(control_frame, text="Copy Translation", 
                            command=self.copy_translation)
        copy_btn.pack(side=tk.LEFT, padx=(0, 10))

        detect_btn = ttk.Button(control_frame, text="Detect Language", 
                              command=self.detect_language)
        detect_btn.pack(side=tk.LEFT)

        # Output text frame
        output_frame = ttk.LabelFrame(main_frame, text="Translation", padding="10")
        output_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)

        # Output text area
        self.output_text = scrolledtext.ScrolledText(output_frame, height=8, wrap=tk.WORD,
                                                    font=('Arial', 11), state=tk.DISABLED)
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, 
                              relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))

        # Initialize language lists
        self.populate_languages()

        # Bind events
        self.input_text.bind('<Control-Return>', lambda e: self.translate_text())

    def populate_languages(self):
        """Populate language comboboxes with supported languages"""
        try:
            # Get all supported languages from googletrans
            languages = dict(LANGUAGES)

            # Create display format: "Language Name (code)"
            language_list = []
            for code, name in languages.items():
                display_name = f"{name.title()} ({code})"
                language_list.append((display_name, code))

            # Sort by language name
            language_list.sort()

            # Add auto-detect option for source
            source_options = [("Auto-detect", "auto")] + language_list
            target_options = language_list

            # Populate comboboxes
            self.source_lang['values'] = [item[0] for item in source_options]
            self.target_lang['values'] = [item[0] for item in target_options]

            # Store the mapping for easy lookup
            self.source_lang_map = {item[0]: item[1] for item in source_options}
            self.target_lang_map = {item[0]: item[1] for item in target_options}

            # Set default values
            self.source_lang.set("Auto-detect")
            # Find and set English as default target
            for display_name, code in target_options:
                if code == 'en':
                    self.target_lang.set(display_name)
                    break

            self.status_var.set(f"Loaded {len(language_list)} languages")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load languages: {str(e)}")
            self.status_var.set("Error loading languages")

    def get_language_code(self, combobox, lang_map):
        """Get language code from combobox selection"""
        selection = combobox.get()
        return lang_map.get(selection, 'en')

    def translate_text(self):
        """Translate text from input to output"""
        input_text = self.input_text.get(1.0, tk.END).strip()

        if not input_text:
            messagebox.showwarning("Warning", "Please enter text to translate")
            return

        source_code = self.get_language_code(self.source_lang, self.source_lang_map)
        target_code = self.get_language_code(self.target_lang, self.target_lang_map)

        if source_code == target_code and source_code != 'auto':
            messagebox.showinfo("Info", "Source and target languages are the same")
            return

        # Start translation in separate thread to prevent UI freezing
        self.status_var.set("Translating...")
        self.root.config(cursor="wait")

        thread = threading.Thread(target=self._perform_translation, 
                                args=(input_text, source_code, target_code))
        thread.daemon = True
        thread.start()

    def _perform_translation(self, text, source_code, target_code):
        """Perform translation in background thread"""
        try:
            # Perform translation
            if source_code == 'auto':
                result = self.translator.translate(text, dest=target_code)
                detected_lang = result.src
            else:
                result = self.translator.translate(text, src=source_code, dest=target_code)
                detected_lang = source_code

            # Update UI in main thread
            self.root.after(0, self._update_translation_result, result, detected_lang)

        except Exception as e:
            self.root.after(0, self._handle_translation_error, str(e))

    def _update_translation_result(self, result, detected_lang):
        """Update UI with translation result"""
        # Enable output text for editing
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, result.text)
        self.output_text.config(state=tk.DISABLED)

        # Update status
        detected_name = LANGUAGES.get(detected_lang, detected_lang).title()
        target_name = LANGUAGES.get(result.dest, result.dest).title()
        self.status_var.set(f"Translated from {detected_name} to {target_name}")

        # Reset cursor
        self.root.config(cursor="")

    def _handle_translation_error(self, error_msg):
        """Handle translation errors"""
        messagebox.showerror("Translation Error", f"Translation failed: {error_msg}")
        self.status_var.set("Translation failed")
        self.root.config(cursor="")

    def detect_language(self):
        """Detect the language of input text"""
        input_text = self.input_text.get(1.0, tk.END).strip()

        if not input_text:
            messagebox.showwarning("Warning", "Please enter text to detect language")
            return

        try:
            self.status_var.set("Detecting language...")
            detection = self.translator.detect(input_text)

            detected_lang = detection.lang
            confidence = detection.confidence
            lang_name = LANGUAGES.get(detected_lang, detected_lang).title()

            # Update source language selection
            for display_name, code in self.source_lang_map.items():
                if code == detected_lang:
                    self.source_lang.set(display_name)
                    break

            messagebox.showinfo("Language Detection", 
                              f"Detected Language: {lang_name}\n"
                              f"Confidence: {confidence:.2%}")

            self.status_var.set(f"Detected: {lang_name} ({confidence:.2%} confidence)")

        except Exception as e:
            messagebox.showerror("Error", f"Language detection failed: {str(e)}")
            self.status_var.set("Detection failed")

    def swap_languages(self):
        """Swap source and target languages"""
        source_selection = self.source_lang.get()
        target_selection = self.target_lang.get()

        # Don't swap if source is auto-detect
        if source_selection == "Auto-detect":
            messagebox.showinfo("Info", "Cannot swap when auto-detect is selected")
            return

        # Swap the selections
        self.source_lang.set(target_selection)
        self.target_lang.set(source_selection)

        self.status_var.set("Languages swapped")

    def clear_all(self):
        """Clear all text areas"""
        self.input_text.delete(1.0, tk.END)
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete(1.0, tk.END)
        self.output_text.config(state=tk.DISABLED)
        self.status_var.set("Cleared all text")

    def copy_translation(self):
        """Copy translation to clipboard"""
        translation = self.output_text.get(1.0, tk.END).strip()
        if translation:
            pyperclip.copy(translation)
            self.status_var.set("Translation copied to clipboard")
        else:
            messagebox.showinfo("Info", "No translation to copy")

class EnhancedTranslator:
    """Enhanced version with additional features"""

    def __init__(self):
        self.translator = Translator()
        self.supported_languages = LANGUAGES

    def translate_text(self, text, target_lang='en', source_lang='auto'):
        """
        Translate text to target language

        Args:
            text (str): Text to translate
            target_lang (str): Target language code (default: 'en')
            source_lang (str): Source language code (default: 'auto')

        Returns:
            dict: Translation result with original text, translated text, and metadata
        """
        try:
            result = self.translator.translate(text, src=source_lang, dest=target_lang)

            return {
                'original_text': text,
                'translated_text': result.text,
                'source_language': result.src,
                'target_language': result.dest,
                'source_language_name': self.supported_languages.get(result.src, result.src).title(),
                'target_language_name': self.supported_languages.get(result.dest, result.dest).title()
            }
        except Exception as e:
            raise Exception(f"Translation failed: {str(e)}")

    def detect_language(self, text):
        """
        Detect the language of given text

        Args:
            text (str): Text to analyze

        Returns:
            dict: Detection result with language code, name, and confidence
        """
        try:
            detection = self.translator.detect(text)
            return {
                'language_code': detection.lang,
                'language_name': self.supported_languages.get(detection.lang, detection.lang).title(),
                'confidence': detection.confidence
            }
        except Exception as e:
            raise Exception(f"Language detection failed: {str(e)}")

    def translate_batch(self, texts, target_lang='en', source_lang='auto'):
        """
        Translate multiple texts at once

        Args:
            texts (list): List of texts to translate
            target_lang (str): Target language code
            source_lang (str): Source language code

        Returns:
            list: List of translation results
        """
        results = []
        for text in texts:
            try:
                result = self.translate_text(text, target_lang, source_lang)
                results.append(result)
            except Exception as e:
                results.append({'error': str(e), 'original_text': text})
        return results

    def get_supported_languages(self):
        """
        Get list of all supported languages

        Returns:
            dict: Dictionary of language codes and names
        """
        return self.supported_languages.copy()

def main():
    """Main function to run the translator application"""
    # Create main window
    root = tk.Tk()

    # Apply modern styling
    style = ttk.Style()
    style.theme_use('clam')  # Use a modern theme

    # Configure custom styles
    style.configure('Accent.TButton', foreground='white', background='#0078D4')
    style.map('Accent.TButton', 
              background=[('active', '#106EBE')],
              foreground=[('active', 'white')])

    # Create translator application
    app = LanguageTranslator(root)

    # Start the GUI event loop
    root.mainloop()

# Console-based translator for command line usage
def console_translator():
    """Simple console-based translator"""
    print("=== Python Language Translator ===")
    print("Supported languages include: English, Spanish, French, German, Chinese, Japanese, and 100+ more!")
    print("Enter 'quit' to exit, 'languages' to see supported languages\n")

    translator = EnhancedTranslator()

    while True:
        try:
            # Get input text
            text = input("Enter text to translate: ").strip()

            if text.lower() == 'quit':
                print("Goodbye!")
                break

            if text.lower() == 'languages':
                print("\nSupported Languages:")
                languages = translator.get_supported_languages()
                for code, name in sorted(languages.items()):
                    print(f"  {code}: {name.title()}")
                print()
                continue

            if not text:
                continue

            # Get target language
            target = input("Target language code (e.g., 'es' for Spanish, 'en' for English): ").strip()
            if not target:
                target = 'en'  # Default to English

            # Detect source language
            detection = translator.detect_language(text)
            print(f"Detected language: {detection['language_name']} (confidence: {detection['confidence']:.2%})")

            # Translate
            result = translator.translate_text(text, target_lang=target)

            print(f"\nOriginal ({result['source_language_name']}): {result['original_text']}")
            print(f"Translation ({result['target_language_name']}): {result['translated_text']}\n")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}\n")

if __name__ == "__main__":
    # Check if running in GUI mode or console mode
    import sys

    # Install required packages if not available
    required_packages = ['googletrans==3.1.0a0', 'pyperclip']

    print("Python Universal Language Translator")
    print("====================================")

    if len(sys.argv) > 1 and sys.argv[1] == '--console':
        console_translator()
    else:
        print("Starting GUI application...")
        print("For console mode, run: python translator.py --console")
        main()
