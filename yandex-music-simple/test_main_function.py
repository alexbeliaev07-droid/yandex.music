"""
Минимальный юнит-тест для main() - только один фрагмент
"""
from unittest.mock import patch

# Тестируем только функцию main()
def test_main_return_codes():
    """Проверяем коды возврата main() в разных сценариях"""
    from test_yandex_music import main
    
    with patch('test_yandex_music.YandexMusicTester') as MockTester:
        # 1. Успех
        MockTester.return_value.run_all_tests.return_value = True
        assert main() == 0
        
        # 2. Проблемы
        MockTester.return_value.run_all_tests.return_value = False
        assert main() == 1
        
    # 3. Ошибка
    with patch('test_yandex_music.YandexMusicTester', side_effect=Exception):
        assert main() == 2

if __name__ == "__main__":
    test_main_return_codes()
    print("✅ Все тесты пройдены!")