"""
Configuration Management Module
Handles application settings and preferences
"""

import os
import yaml
import json
from pathlib import Path
from typing import Any, Dict, Optional
from loguru import logger


class Config:
    """Application configuration manager"""

    DEFAULT_CONFIG = {
        'app': {
            'name': 'AI Sign Language Translator',
            'version': '1.0.0',
            'language': 'en',
            'theme': 'light',
        },
        'video': {
            'camera_index': 0,
            'resolution': {
                'width': 1280,
                'height': 720,
            },
            'fps': 30,
            'mirror': True,
        },
        'detection': {
            'max_hands': 2,
            'min_detection_confidence': 0.7,
            'min_tracking_confidence': 0.5,
        },
        'recognition': {
            'confidence_threshold': 0.7,
            'enable_ml_model': False,
            'model_path': '',
        },
        'translation': {
            'sign_language': 'ASL',
            'word_timeout': 2.0,
            'sentence_timeout': 5.0,
        },
        'ui': {
            'window_width': 1400,
            'window_height': 900,
            'show_landmarks': True,
            'show_fps': True,
            'show_confidence': True,
        },
        'advanced': {
            'enable_logging': True,
            'log_level': 'INFO',
            'save_screenshots': False,
            'screenshot_dir': 'screenshots',
        },
    }

    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize configuration manager

        Args:
            config_path: Path to configuration file
        """
        self.config_path = config_path or self._get_default_config_path()
        self.config = self.DEFAULT_CONFIG.copy()

        # Create config directory if it doesn't exist
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)

        # Load existing config or create new one
        if os.path.exists(self.config_path):
            self.load()
        else:
            self.save()

    @staticmethod
    def _get_default_config_path() -> str:
        """Get default configuration file path"""
        if os.name == 'nt':  # Windows
            app_data = os.getenv('APPDATA')
            config_dir = os.path.join(app_data, 'AISignLanguageTranslator')
        else:  # Linux/Mac
            home = os.path.expanduser('~')
            config_dir = os.path.join(home, '.config', 'ai-sign-translator')

        os.makedirs(config_dir, exist_ok=True)
        return os.path.join(config_dir, 'config.yaml')

    def load(self) -> bool:
        """
        Load configuration from file

        Returns:
            True if successful
        """
        try:
            with open(self.config_path, 'r') as f:
                loaded_config = yaml.safe_load(f)

            if loaded_config:
                # Merge with defaults (in case new settings were added)
                self._merge_configs(self.config, loaded_config)

            logger.info(f"Configuration loaded from: {self.config_path}")
            return True

        except Exception as e:
            logger.warning(f"Failed to load config, using defaults: {e}")
            return False

    def save(self) -> bool:
        """
        Save configuration to file

        Returns:
            True if successful
        """
        try:
            with open(self.config_path, 'w') as f:
                yaml.dump(self.config, f, default_flow_style=False, indent=2)

            logger.info(f"Configuration saved to: {self.config_path}")
            return True

        except Exception as e:
            logger.error(f"Failed to save config: {e}")
            return False

    def _merge_configs(self, base: Dict, update: Dict):
        """Recursively merge update dict into base dict"""
        for key, value in update.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                self._merge_configs(base[key], value)
            else:
                base[key] = value

    def get(self, key_path: str, default: Any = None) -> Any:
        """
        Get configuration value using dot notation

        Args:
            key_path: Configuration key path (e.g., 'video.resolution.width')
            default: Default value if key not found

        Returns:
            Configuration value
        """
        keys = key_path.split('.')
        value = self.config

        try:
            for key in keys:
                value = value[key]
            return value
        except (KeyError, TypeError):
            return default

    def set(self, key_path: str, value: Any):
        """
        Set configuration value using dot notation

        Args:
            key_path: Configuration key path
            value: Value to set
        """
        keys = key_path.split('.')
        config = self.config

        # Navigate to the parent dictionary
        for key in keys[:-1]:
            if key not in config:
                config[key] = {}
            config = config[key]

        # Set the value
        config[keys[-1]] = value

    def reset_to_defaults(self):
        """Reset configuration to default values"""
        self.config = self.DEFAULT_CONFIG.copy()
        self.save()
        logger.info("Configuration reset to defaults")

    def export_config(self, filepath: str, format: str = 'yaml') -> bool:
        """
        Export configuration to file

        Args:
            filepath: Output file path
            format: Export format ('yaml' or 'json')

        Returns:
            True if successful
        """
        try:
            with open(filepath, 'w') as f:
                if format == 'json':
                    json.dump(self.config, f, indent=2)
                else:
                    yaml.dump(self.config, f, default_flow_style=False, indent=2)

            logger.info(f"Config exported to: {filepath}")
            return True

        except Exception as e:
            logger.error(f"Failed to export config: {e}")
            return False

    def import_config(self, filepath: str) -> bool:
        """
        Import configuration from file

        Args:
            filepath: Input file path

        Returns:
            True if successful
        """
        try:
            with open(filepath, 'r') as f:
                if filepath.endswith('.json'):
                    imported = json.load(f)
                else:
                    imported = yaml.safe_load(f)

            self._merge_configs(self.config, imported)
            self.save()

            logger.info(f"Config imported from: {filepath}")
            return True

        except Exception as e:
            logger.error(f"Failed to import config: {e}")
            return False

    def get_all(self) -> Dict:
        """Get entire configuration dictionary"""
        return self.config.copy()

    def __getitem__(self, key: str) -> Any:
        """Allow dictionary-style access"""
        return self.get(key)

    def __setitem__(self, key: str, value: Any):
        """Allow dictionary-style setting"""
        self.set(key, value)
