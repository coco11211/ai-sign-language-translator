"""
Unit tests for SignLanguageTranslator module
"""

import pytest
from ai_sign_translator.core.translator import SignLanguageTranslator


class TestSignLanguageTranslator:
    """Test suite for SignLanguageTranslator class"""

    @pytest.fixture
    def translator(self):
        """Create SignLanguageTranslator instance"""
        return SignLanguageTranslator(language='ASL')

    def test_initialization(self, translator):
        """Test translator initialization"""
        assert translator is not None
        assert translator.language == 'ASL'
        assert translator.word_timeout == 2.0
        assert translator.sentence_timeout == 5.0

    def test_add_letter_gesture(self, translator):
        """Test adding letter gestures"""
        result = translator.add_gesture('H')
        assert result['current_word'] == 'H'

        result = translator.add_gesture('I')
        assert result['current_word'] == 'HI'

    def test_add_word_gesture(self, translator):
        """Test adding complete word gestures"""
        result = translator.add_gesture('HELLO')

        assert 'HELLO' in result['current_sentence']
        assert result['current_word'] == ''

    def test_complete_word(self, translator):
        """Test manual word completion"""
        translator.add_gesture('C')
        translator.add_gesture('A')
        translator.add_gesture('T')

        translator.force_complete_word()

        status = translator.get_translation_status()
        assert 'CAT' in status['current_sentence']

    def test_complete_sentence(self, translator):
        """Test manual sentence completion"""
        translator.add_gesture('H')
        translator.add_gesture('I')
        translator.force_complete_word()

        translator.force_complete_sentence()

        status = translator.get_translation_status()
        assert 'HI' in status['translated_text']

    def test_undo_last_letter(self, translator):
        """Test undoing last letter"""
        translator.add_gesture('A')
        translator.add_gesture('B')

        result = translator.undo_last_letter()
        assert result is True

        status = translator.get_translation_status()
        assert status['current_word'] == 'A'

    def test_clear_all(self, translator):
        """Test clearing all translation"""
        translator.add_gesture('H')
        translator.add_gesture('I')

        translator.clear_all()

        status = translator.get_translation_status()
        assert status['current_word'] == ''
        assert status['current_sentence'] == ''
        assert status['translated_text'] == ''

    def test_set_language(self, translator):
        """Test changing language"""
        translator.set_language('BSL')
        assert translator.language == 'BSL'


if __name__ == '__main__':
    pytest.main([__file__])
