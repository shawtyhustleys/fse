from collections import Counter, defaultdict
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from z1 import attach_workouts_to_users, load_users_data, load_workouts_data

def plot_workout_types_pie(workouts):
    """Строит круговую диаграмму распределения типов тренировок."""
    counts = Counter(w['type'] for w in workouts)
    labels = list(counts.keys())
    values = list(counts.values())

    plt.figure(figsize=(7, 6))
    plt.pie(values, labels=labels, autopct='%1.1f%%', startangle=90)
    plt.title('Распределение типов тренировок')
    plt.tight_layout()
def plot_user_activity_bar(users):
    """Строит столбчатую диаграмму количества тренировок по пользователям."""
    data = sorted(
        ((u['name'], len(u.get('workouts', []))) for u in users),
        key=lambda item: item[1],
        reverse=True,
    )
    names = [name for name, _ in data]
    counts = [count for _, count in data]

    plt.figure(figsize=(10, 5))
    bars = plt.bar(names, counts, color='#a6d8e7')
    for bar, val in zip(bars, counts):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            val + 0.15,
            str(val),
            ha='center',
            va='bottom',
            fontsize=8,
        )
    plt.title('Активность пользователей (количество тренировок)')
    plt.xlabel('Пользователи')
    plt.ylabel('Количество тренировок')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()

def plot_workout_efficiency_bar(workouts):
    """Строит столбчатую диаграмму эффективности типов тренировок (ккал/мин)."""
    grouped = defaultdict(list)
    for workout in workouts:
        grouped[workout['type']].append(workout)
    
    efficiency = []
    for w_type, items in grouped.items():
        total_calories = sum(w['calories'] for w in items)
        total_minutes = sum(w['duration'] for w in items)
        efficiency.append((w_type, total_calories / total_minutes if total_minutes else 0.0))

    efficiency.sort(key=lambda item: item[1], reverse=True)
    types = [w_type for w_type, _ in efficiency]
    values = [val for _, val in efficiency]

    plt.figure(figsize=(9, 5))
    bars = plt.bar(types, values, color='#9b42a8')
    for bar, val in zip(bars, values):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            val + 0.12,
            f'{val:.2f}',
            ha='center',
            va='bottom',
            fontsize=8,
        )
    plt.title('Эффективность тренировок (калории/минуту)')
    plt.xlabel('Тип тренировки')
    plt.ylabel('Калории в минуту')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()

def plot_users_calories_comparison(users):
    """Строит сравнительную диаграмму общих калорий с окраской по уровню подготовки."""
    level_colors = {
        'продвинутый': '#ff2e1f',
        'средний': '#ffa500',
        'начальный': '#44ad49',
    }
    rows = [
        (
            u['name'],
            sum(w['calories'] for w in u.get('workouts', [])),
            u['fitness_level'].lower(),
        )
        for u in users
    ]
    rows.sort(key=lambda item: item[1], reverse=True)
    names = [name for name, _, _ in rows]
    calories = [cal for _, cal, _ in rows]
    colors = [level_colors.get(level, '#888888') for _, _, level in rows]

    plt.figure(figsize=(11, 5))
    bars = plt.bar(names, calories, color=colors)
    for bar, val in zip(bars, calories):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            val + 50,
            f'{val:,}',
            ha='center',
            va='bottom',
            fontsize=8,
        )
    legend_handles = [
        Patch(facecolor='#ff2e1f', label='Продвинутый'),
        Patch(facecolor='#ffa500', label='Средний'),
        Patch(facecolor='#44ad49', label='Начальный'),
    ]
    plt.legend(handles=legend_handles)
    plt.title('Сравнение пользователей по общим затраченным калориям')
    plt.xlabel('Пользователи')
    plt.ylabel('Общие калории')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()

def main():
    users = load_users_data('users.xml')
    workouts = load_workouts_data('workouts.xml')
    if not users or not workouts:
        return
    attach_workouts_to_users(users, workouts)
    plot_workout_types_pie(workouts)
    plot_user_activity_bar(users)
    plot_workout_efficiency_bar(workouts)
    plot_users_calories_comparison(users)
    plt.show()

if __name__ == '__main__':
    main()