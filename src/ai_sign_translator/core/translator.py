"""
Sign Language Translator Module
Translates between sign language gestures and text
"""

from typing import List, Optional, Dict
from loguru import logger
from collections import deque
import time


class SignLanguageTranslator:
    """Translates sign language gestures to text and vice versa"""

    def __init__(
        self,
        language: str = "ASL",
        word_timeout: float = 2.0,
        sentence_timeout: float = 5.0,
    ):
        """
        Initialize the translator

        Args:
            language: Sign language type (ASL, BSL, etc.)
            word_timeout: Seconds of no gesture to complete a word
            sentence_timeout: Seconds of no gesture to complete a sentence
        """
        self.language = language
        self.word_timeout = word_timeout
        self.sentence_timeout = sentence_timeout

        # Translation buffers
        self.current_word = []
        self.current_sentence = []
        self.last_gesture_time = time.time()
        self.last_gesture = None

        # Output text
        self.translated_text = ""

        logger.info(f"SignLanguageTranslator initialized for {language}")

    def add_gesture(self, gesture: str) -> Dict[str, any]:
        """
        Add a detected gesture to the translation buffer

        Args:
            gesture: Detected gesture/letter

        Returns:
            Dictionary with translation status and current text
        """
        current_time = time.time()
        time_since_last = current_time - self.last_gesture_time

        # Check if we should complete the current word
        if time_since_last > self.word_timeout and self.current_word:
            self._complete_word()

        # Check if we should complete the current sentence
        if time_since_last > self.sentence_timeout and self.current_sentence:
            self._complete_sentence()

        # Avoid duplicate consecutive gestures
        if gesture != self.last_gesture:
            # Check if gesture is a complete word or a letter
            if self._is_complete_word(gesture):
                # Add as complete word
                self.current_sentence.append(gesture)
                logger.debug(f"Added word: {gesture}")
            else:
                # Add as letter to current word
                self.current_word.append(gesture)
                logger.debug(f"Added letter: {gesture}")

            self.last_gesture = gesture
            self.last_gesture_time = current_time

        return self.get_translation_status()

    def _is_complete_word(self, gesture: str) -> bool:
        """Check if gesture represents a complete word"""
        complete_words = [
            'HELLO', 'GOODBYE', 'THANK_YOU', 'PLEASE',
            'YES', 'NO', 'HELP', 'SORRY', 'LOVE', 'FAMILY'
        ]
        return gesture in complete_words

    def _complete_word(self):
        """Complete the current word and add to sentence"""
        if self.current_word:
            word = ''.join(self.current_word)
            self.current_sentence.append(word)
            logger.info(f"Completed word: {word}")
            self.current_word = []

    def _complete_sentence(self):
        """Complete the current sentence and add to translated text"""
        if self.current_sentence:
            sentence = ' '.join(self.current_sentence)
            if self.translated_text:
                self.translated_text += ". " + sentence
            else:
                self.translated_text = sentence
            logger.info(f"Completed sentence: {sentence}")
            self.current_sentence = []

    def get_current_word(self) -> str:
        """Get the current word being formed"""
        return ''.join(self.current_word)

    def get_current_sentence(self) -> str:
        """Get the current sentence being formed"""
        words = self.current_sentence.copy()
        if self.current_word:
            words.append(''.join(self.current_word))
        return ' '.join(words)

    def get_translated_text(self) -> str:
        """Get all translated text"""
        full_text = self.translated_text
        current = self.get_current_sentence()
        if current:
            if full_text:
                full_text += ". " + current
            else:
                full_text = current
        return full_text

    def get_translation_status(self) -> Dict[str, any]:
        """
        Get current translation status

        Returns:
            Dictionary with current word, sentence, and full text
        """
        return {
            'current_word': self.get_current_word(),
            'current_sentence': self.get_current_sentence(),
            'translated_text': self.get_translated_text(),
            'last_gesture': self.last_gesture,
            'time_since_last': time.time() - self.last_gesture_time,
        }

    def force_complete_word(self):
        """Manually complete the current word"""
        self._complete_word()

    def force_complete_sentence(self):
        """Manually complete the current sentence"""
        self._complete_word()
        self._complete_sentence()

    def clear_current_word(self):
        """Clear the current word buffer"""
        self.current_word = []
        logger.debug("Current word cleared")

    def clear_current_sentence(self):
        """Clear the current sentence buffer"""
        self.current_word = []
        self.current_sentence = []
        logger.debug("Current sentence cleared")

    def clear_all(self):
        """Clear all translation buffers"""
        self.current_word = []
        self.current_sentence = []
        self.translated_text = ""
        self.last_gesture = None
        logger.info("All translation buffers cleared")

    def undo_last_letter(self):
        """Remove the last letter from current word"""
        if self.current_word:
            removed = self.current_word.pop()
            logger.debug(f"Removed letter: {removed}")
            return True
        return False

    def undo_last_word(self):
        """Remove the last word from current sentence"""
        if self.current_sentence:
            removed = self.current_sentence.pop()
            logger.debug(f"Removed word: {removed}")
            return True
        elif self.current_word:
            self.current_word = []
            logger.debug("Removed current word")
            return True
        return False

    def set_language(self, language: str):
        """Change the sign language type"""
        self.language = language
        logger.info(f"Language changed to: {language}")

    def export_text(self, filepath: str) -> bool:
        """
        Export translated text to file

        Args:
            filepath: Path to save the text file

        Returns:
            True if successful
        """
        try:
            text = self.get_translated_text()
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(text)
            logger.info(f"Text exported to: {filepath}")
            return True
        except Exception as e:
            logger.error(f"Failed to export text: {e}")
            return False
