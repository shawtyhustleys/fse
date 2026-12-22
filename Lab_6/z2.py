from collections import Counter, defaultdict
from z1 import attach_workouts_to_users, load_users_data, load_workouts_data


def analyze_user_activity(users):
    """Считает активность пользователей и выводит ТОП-3 самых активных."""
    ranking = []
    for user in users:
        user_workouts = user.get('workouts', [])
        count = len(user_workouts)
        total_calories = sum(w['calories'] for w in user_workouts)
        total_hours = sum(w['duration'] for w in user_workouts) / 60
        ranking.append({
            'user': user,
            'workouts_count': count,
            'total_calories': total_calories,
            'total_hours': total_hours,
        })
    ranking.sort(key=lambda item: (item['workouts_count'], item['total_calories']), reverse=True)
    print('ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:')
    for idx, entry in enumerate(ranking[:3], start=1):
        u = entry['user']
        print(f"{idx}. {u['name']} ({u['fitness_level']}):")
        print(f"   Тренировок: {entry['workouts_count']}")
        print(f"   Калорий: {entry['total_calories']}")
        print(f"   Время: {entry['total_hours']:.1f} часов")
        print()
    return ranking
def analyze_workout_types(workouts):
    """Группирует тренировки по типу и выводит долю, среднее время и калории."""
    grouped = defaultdict(list)
    for workout in workouts:
        grouped[workout['type']].append(workout)

    total = len(workouts)
    summary = {}

    print('РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:')
    for w_type, items in grouped.items():
        count = len(items)
        share = (count / total * 100) if total else 0.0
        avg_duration = sum(w['duration'] for w in items) / count
        avg_calories = sum(w['calories'] for w in items) / count
        summary[w_type] = {
            'count': count,
            'share': share,
            'avg_duration': avg_duration,
            'avg_calories': avg_calories,
        }
        print(f'  {w_type.capitalize()}: {count} тренировок ({share:.1f}%)')
        print(f'    Средняя длительность: {round(avg_duration)} мин')
        print(f'    Средние калории: {round(avg_calories)} ккал')
    print()
    return summary


def find_user_workouts(users, user_name):
    """Находит и возвращает список тренировок пользователя по имени (без учёта регистра)."""
    user = next((u for u in users if u['name'].lower() == user_name.lower()), None)
    if user is None:
        return []
    return list(user.get('workouts', []))


def analyze_user(user, workouts):
    """Выводит и возвращает детальную сводку по тренировкам выбранного пользователя."""
    if user is None:
        print('Пользователь не найден')
        return None
    count = len(workouts)
    total_calories = sum(w['calories'] for w in workouts)
    total_hours = sum(w['duration'] for w in workouts) / 60
    total_distance = sum(w['distance'] for w in workouts)
    avg_calories = round(total_calories / count) if count else 0
    fav_type = Counter(w['type'] for w in workouts).most_common(1)[0][0] if count else 'нет'
    report = {
        'name': user['name'],
        'workouts_count': count,
        'total_calories': total_calories,
        'total_hours': total_hours,
        'total_distance': total_distance,
        'avg_calories': avg_calories,
        'favorite_type': fav_type,
    }
    print(f"ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user['name']}")
    print('=' * 45)
    print(f"Возраст: {user['age']} лет, Вес: {user['weight']} кг")
    print(f"Уровень: {user['fitness_level']}")
    print(f'Тренировок: {count}')
    print(f'Сожжено калорий: {total_calories}')
    print(f'Общее время: {total_hours:.1f} часов')
    print(f'Пройдено дистанции: {total_distance:.1f} км')
    print(f'Средние калории за тренировку: {avg_calories}')
    print(f'Любимый тип тренировки: {fav_type}')
    print()
    return report

def main():
    users = load_users_data('users.xml')
    workouts = load_workouts_data('workouts.xml')
    if not users or not workouts:
        return

    attach_workouts_to_users(users, workouts)
    analyze_user_activity(users)
    analyze_workout_types(workouts)

    target_name = 'Борис'
    target_user = next((u for u in users if u['name'].lower() == target_name.lower()), None)
    user_workouts = find_user_workouts(users, target_name)
    analyze_user(target_user, user_workouts)

if __name__ == '__main__':
    main()