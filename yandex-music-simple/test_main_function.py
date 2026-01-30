"""
Краткий юнит-тест для функции main() из test_yandex_music.py
"""

import unittest
from unittest.mock import patch, MagicMock
import sys
import io


def test_main():
    """Тест основной функции main()"""
    print("\n🧪 Тестирование функции main()")
    
    # Импортируем только функцию main
    from test_yandex_music import main
    
    # Тест 1: Успешное выполнение
    print("\nТест 1: Успешное выполнение")
    with patch('test_yandex_music.YandexMusicTester') as MockTester:
        mock_instance = MagicMock()
        mock_instance.run_all_tests.return_value = True
        MockTester.return_value = mock_instance
        
        result = main()
        assert result == 0, f"Ожидался код 0, получен {result}"
        print("✅ Тест 1 пройден: main() возвращает 0 при успехе")
    
    # Тест 2: Выполнение с проблемами
    print("\nТест 2: Выполнение с проблемами")
    with patch('test_yandex_music.YandexMusicTester') as MockTester:
        mock_instance = MagicMock()
        mock_instance.run_all_tests.return_value = False
        MockTester.return_value = mock_instance
        
        result = main()
        assert result == 1, f"Ожидался код 1, получен {result}"
        print("✅ Тест 2 пройден: main() возвращает 1 при проблемах")
    
    # Тест 3: Критическая ошибка
    print("\nТест 3: Критическая ошибка")
    with patch('test_yandex_music.YandexMusicTester', side_effect=Exception("Test error")):
        result = main()
        assert result == 2, f"Ожидался код 2, получен {result}"
        print("✅ Тест 3 пройден: main() возвращает 2 при критической ошибке")
    
    print("\n🎉 Все тесты функции main() пройдены!")


if __name__ == "__main__":
    test_main()