import io
from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file
from core.patterns.proxy import RealStatsService, CachedStatsServiceProxy
from core.patterns.strategy import PercentageStrategy, StreakStrategy
from core.patterns.template_method import CSVReportGenerator, PDFReportGenerator
from core.app_state import facade

stats_bp = Blueprint('stats', __name__)

# Инициализируем сервисы (Паттерн Proxy)
real_stats = RealStatsService()
proxy_stats = CachedStatsServiceProxy(real_stats)

@stats_bp.route('/stats')
def index():
    """Главная страница статистики."""
    items = list(facade.storage._db_items.values())
    history = [item.completed for item in items]
    
    # Proxy: получаем процент выполнения для каждого элемента через кэш
    stats_per_item = {}
    for item in items:
        stats_per_item[item.get_id()] = proxy_stats.get_completion_percent(item.get_id())

    return render_template('stats.html', history=history, items=items, stats_per_item=stats_per_item)

@stats_bp.route('/stats/calculate', methods=['POST'])
def calculate():
    strategy_type = request.form.get('strategy_type')
    items = list(facade.storage._db_items.values())
    history = [item.completed for item in items]

    if strategy_type == 'percent':
        strategy = PercentageStrategy()
        result = strategy.calculate(history)
        value = result['percentage']
        flash(f'Результат (В процентах): {value:.1f}%', 'success')
    elif strategy_type == 'streak':
        strategy = StreakStrategy()
        result = strategy.calculate(history)
        value = result['current_streak']
        flash(f'Результат (Текущий стрик): {value} дней подряд', 'success')
    else:
        flash('Неизвестный тип стратегии', 'danger')

    return redirect(url_for('stats.index'))

@stats_bp.route('/stats/export/<format>')
def export(format):
    items = list(facade.storage._db_items.values())

    if format == 'csv':
        generator = CSVReportGenerator()
        content = generator.generate_report(items)
        buffer = io.BytesIO(content.encode('utf-8-sig'))
        buffer.seek(0)
        return send_file(
            buffer,
            mimetype='text/csv',
            as_attachment=True,
            download_name='habit_report.csv'
        )
    elif format == 'pdf':
        generator = PDFReportGenerator()
        content = generator.generate_report(items)
        buffer = io.BytesIO(content.encode('utf-8'))
        buffer.seek(0)
        return send_file(
            buffer,
            mimetype='text/plain',
            as_attachment=True,
            download_name='habit_report.txt'
        )
    else:
        flash('Неизвестный формат экспорта.', 'warning')
        return redirect(url_for('stats.index'))
