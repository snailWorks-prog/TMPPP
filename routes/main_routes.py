from flask import Blueprint, render_template, request, redirect, url_for, flash
from core.patterns.facade import TrackerFacade

main_bp = Blueprint('main', __name__)

# ВАЖНО: facade создаётся на уровне модуля (не внутри функции),
# чтобы CommandHistory сохранял состояние между запросами в рамках сессии сервера.
from core.app_state import facade


@main_bp.route('/')
def index():
    items = list(facade.storage._db_items.values())
    projects = list(facade.storage._db_projects.values())
    history_count = facade.get_history_count()
    return render_template('index.html',
                           habits=items,
                           projects=projects,
                           history_count=history_count)


@main_bp.route('/add_habit', methods=['POST'])
def add_habit():
    name = request.form.get('name')
    schedule = request.form.get('schedule')
    goal_days = request.form.get('goal_days', type=int)
    reward = request.form.get('reward', '')
    if name and schedule and goal_days:
        facade.create_and_save_habit(
            name=name, schedule=schedule,
            goal_days=goal_days, reward=reward
        )
    for category, message in facade.notification_service.pop_messages():
        flash(message, category)
    return redirect(url_for('main.index'))


@main_bp.route('/complete/<int:item_id>', methods=['POST'])
def complete_item(item_id):
    """
    Отмечает элемент как выполненный через паттерн Command.
    Команда записывается в CommandHistory — её можно отменить через /undo.
    """
    success = facade.mark_completed_command(item_id)
    if success:
        for category, message in facade.notification_service.pop_messages():
            flash(message, category)
    else:
        flash(f'Элемент с ID={item_id} не найден.', 'danger')

    return redirect(url_for('main.index'))


@main_bp.route('/undo', methods=['POST'])
def undo():
    """
    Отменяет последнее действие из CommandHistory (паттерн Command — undo).
    """
    success = facade.undo_last_command()
    if success:
        for category, message in facade.notification_service.pop_messages():
            flash(message, category)
    else:
        flash('Нет действий для отмены.', 'warning')

    return redirect(url_for('main.index'))


@main_bp.route('/delete/<int:item_id>', methods=['POST'])
def delete_item(item_id):
    """Удаляет элемент напрямую (без Command — не отменяется)."""
    success = facade.delete_item(item_id)
    if success:
        for category, message in facade.notification_service.pop_messages():
            flash(message, category)
    else:
        flash(f'Элемент ID={item_id} не найден.', 'danger')

    return redirect(url_for('main.index'))


@main_bp.route('/load_preset', methods=['POST'])
def load_preset():
    preset_type = request.form.get('preset_type')
    count = facade.load_preset(preset_type)
    if count > 0:
        for category, message in facade.notification_service.pop_messages():
            flash(message, category)
    else:
        flash('Неизвестный тип пресета.', 'danger')
    return redirect(url_for('main.index'))


@main_bp.route('/clone/<int:item_id>', methods=['POST'])
def clone_item(item_id):
    success = facade.clone_item(item_id)
    if success:
        for category, message in facade.notification_service.pop_messages():
            flash(message, category)
    else:
        flash(f'Элемент ID={item_id} не найден.', 'danger')
    return redirect(url_for('main.index'))

@main_bp.route('/advance/<int:item_id>', methods=['POST'])
def advance_state(item_id):
    success, new_state = facade.advance_state(item_id)
    for category, message in facade.notification_service.pop_messages():
        flash(message, category)
    if not success and new_state == "Done":
        flash('Элемент уже завершён.', 'warning')
    elif not success:
        flash(f'Элемент ID={item_id} не найден.', 'danger')
    return redirect(url_for('main.index'))

@main_bp.route('/create_project', methods=['POST'])
def create_project():
    name = request.form.get('project_name')
    if name:
        facade.create_project(name)
    for category, message in facade.notification_service.pop_messages():
        flash(message, category)
    return redirect(url_for('main.index'))

@main_bp.route('/add_to_project', methods=['POST'])
def add_to_project():
    project_id = request.form.get('project_id', type=int)
    item_id = request.form.get('item_id', type=int)
    success = facade.add_item_to_project(project_id, item_id)
    if not success:
        flash('Проект или элемент не найден.', 'danger')
    for category, message in facade.notification_service.pop_messages():
        flash(message, category)
    return redirect(url_for('main.index'))

@main_bp.route('/complete_project/<int:project_id>', methods=['POST'])
def complete_project(project_id):
    success = facade.complete_project(project_id)
    if not success:
        flash('Проект не найден.', 'danger')
    for category, message in facade.notification_service.pop_messages():
        flash(message, category)
    return redirect(url_for('main.index'))