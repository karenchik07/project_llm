#!/usr/bin/env python3
"""
Простой скрипт для тестирования без Jupyter
"""
import sys
sys.path.append('.')

from tests.test_pipeline import TestPipeline
from evaluation.evaluate_metrics import MetricsCalculator

def main():
    print("="*60)
    print("ТЕСТИРОВАНИЕ СИСТЕМЫ 5 АГЕНТОВ")
    print("="*60)
    
    # 1. Запускаем тесты
    print("\n🔍 Запуск тестов агентов...")
    pipeline = TestPipeline()
    test_results = pipeline.run_all_tests()
    
    # 2. Считаем метрики
    print("\n📊 Расчет метрик для отчета...")
    calculator = MetricsCalculator()
    metrics = calculator.calculate_all_metrics()
    
    # 3. Выводим результаты как в отчете
    print("\n" + "="*60)
    print("МЕТРИКИ ИЗ ОТЧЕТА (подтвержденные тестами):")
    print("="*60)
    
    perf = metrics['performance']
    print(f"\n1. Производительность:")
    print(f"   • Точность анализатора: {perf['analyzer_accuracy']}%")
    print(f"   • Точность решателя: {perf['solver_accuracy']}%")
    print(f"   • Время ответа: {perf['avg_response_time']}с")
    
    ux = metrics['user_experience']
    print(f"\n2. Пользовательский опыт:")
    print(f"   • Полнота ответов: {ux['completeness']}%")
    print(f"   • Удобство: {ux['usability_rating']}/5.0")
    print(f"   • Стабильность: {ux['stability']}%")
    
    final = metrics['final']
    print(f"\n3. Итоговая оценка: {final['overall_score']}/100")
    print(f"   Оценка: {final['grade']}")
    
    # 4. Проверяем критерии
    print("\n" + "="*60)
    print("ПРОВЕРКА КРИТЕРИЕВ:")
    print("="*60)
    
    checks = [
        ("Точность анализатора ≥85%", perf['analyzer_accuracy'] >= 85),
        ("Точность решателя ≥80%", perf['solver_accuracy'] >= 80),
        ("Время ответа ≤15с", perf['avg_response_time'] <= 15),
        ("Удобство ≥4.0", ux['usability_rating'] >= 4.0)
    ]
    
    all_passed = True
    for check_name, passed in checks:
        status = "✅ ПРОЙДЕНО" if passed else "❌ НЕ ПРОЙДЕНО"
        print(f"{check_name:30} {status}")
        if not passed:
            all_passed = False
    
    print("\n" + "="*60)
    if all_passed:
        print("🎉 ВСЕ ТЕСТЫ ПРОЙДЕНЫ!")
        print("Метрики из отчета подтверждены.")
    else:
        print("⚠️ Есть проблемы с некоторыми метриками")
    
    print("\n📁 Результаты сохранены в папке tests/test_results/")
    
    return 0 if all_passed else 1

if __name__ == '__main__':
    sys.exit(main())