#!/usr/bin/env python3
"""
Главный скрипт запуска тестирования
"""
import sys
import json
from datetime import datetime
from tests.test_pipeline import TestPipeline
from evaluation.evaluate_metrics import MetricsCalculator


def main():
    print("🚀 ЗАПУСК ПОЛНОГО ТЕСТИРОВАНИЯ СИСТЕМЫ")
    print("="*50)
    
    # 1. Запуск тестов
    print("\nЭтап 1: Запуск функциональных тестов...")
    pipeline = TestPipeline()
    test_results = pipeline.run_all_tests()
    
    # Сохранение сырых результатов
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    with open(f'test_results_raw_{timestamp}.json', 'w', encoding='utf-8') as f:
        json.dump(test_results, f, ensure_ascii=False, indent=2)
    
    # 2. Расчет метрик
    print("\nЭтап 2: Расчет метрик качества...")
    calculator = MetricsCalculator()
    metrics = calculator.calculate_all_metrics()
    
    # 3. Генерация отчета
    print("\nЭтап 3: Генерация финального отчета...")
    report = calculator.generate_report(f'final_report_{timestamp}.json')
    
    # 4. Проверка критериев
    print("\n" + "="*50)
    print("ПРОВЕРКА КРИТЕРИЕВ ОТЧЕТА:")
    print("="*50)
    
    criteria = {
        "analyzer_accuracy": metrics['performance']['analyzer_accuracy'] >= 85,
        "solver_accuracy": metrics['performance']['solver_accuracy'] >= 80,
        "response_time": metrics['performance']['avg_response_time'] <= 15,
        "usability": metrics['user_experience']['usability_rating'] >= 4.0,
        "stability": metrics['user_experience']['stability'] >= 99.0
    }
    
    all_passed = all(criteria.values())
    
    for criterion, passed in criteria.items():
        status = "✅ ПРОЙДЕНО" if passed else "❌ НЕ ПРОЙДЕНО"
        print(f"{criterion:20} {status}")
    
    print("\n" + "="*50)
    if all_passed:
        print("🎉 ВСЕ КРИТЕРИИ ВЫПОЛНЕНЫ!")
        print("Система готова к финальной защите.")
    else:
        print("⚠️ НЕ ВСЕ КРИТЕРИИ ВЫПОЛНЕНЫ")
        print("Требуется доработка перед защитой.")
    
    print(f"\n📁 Отчеты сохранены с timestamp: {timestamp}")
    print("1. test_results_raw_[timestamp].json - сырые результаты")
    print("2. final_report_[timestamp].json - финальный отчет")
    
    return 0 if all_passed else 1


if __name__ == '__main__':
    sys.exit(main())