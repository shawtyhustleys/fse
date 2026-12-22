import xml.etree.ElementTree as ET
def load_users_data(filename='users.xml'):
    """Загружает пользователей из XML в список словарей."""
    try:
        users_tree = ET.parse(filename)
        users = []
        for user_elem in users_tree.getroot().findall('user'):
            user = {
                'user_id': int(user_elem.find('user_id').text.strip()),
                'name': user_elem.find('name').text.strip(),
                'age': int(user_elem.find('age').text.strip()),
                'weight': int(user_elem.find('weight').text.strip()),
                'fitness_level': user_elem.find('fitness_level').text.strip(),
                'workouts': [],
            }
            users.append(user)
        return users
    except FileNotFoundError:
        print(f'Файл {filename} не найден')
        return []

def load_workouts_data(filename='workouts.xml'):
    """Загружает тренировки из XML в список словарей."""
    try:
        workouts_tree = ET.parse(filename)
        workouts = []
        for w_elem in workouts_tree.getroot().findall('workout'):
            workout = {
                'workout_id': int(w_elem.find('workout_id').text.strip()),
                'user_id': int(w_elem.find('user_id').text.strip()),
                'date': w_elem.find('date').text.strip(),
                'type': w_elem.find('type').text.strip(),
                'duration': float(w_elem.find('duration').text.strip()),
                'distance': float(w_elem.find('distance').text.strip()),
                'calories': int(float(w_elem.find('calories').text.strip())),
                'avg_heart_rate': int(float(w_elem.find('avg_heart_rate').text.strip())),
                'intensity': w_elem.find('intensity').text.strip(),
            }
            workouts.append(workout)
        return workouts
    except FileNotFoundError:
        print(f'Файл {filename} не найден')
        return []

def attach_workouts_to_users(users, workouts):
    """Распределяет тренировки по пользователям за O(n + m) через индекс по user_id."""
    users_by_id = {user['user_id']: user for user in users}
    for user in users:
        user['workouts'] = []
    for workout in workouts:
        owner = users_by_id.get(workout['user_id'])
        if owner is not None:
            owner['workouts'].append(workout)

def get_stats(users, workouts):
    """Рассчитывает и выводит общую статистику по пользователям и тренировкам."""
    stats = {
        'total_workouts': len(workouts),
        'total_users': len(users),
        'total_calories': sum(w['calories'] for w in workouts),
        'total_hours': sum(w['duration'] for w in workouts) / 60,
        'total_distance': sum(w['distance'] for w in workouts),
    }
    print('ОБЩАЯ СТАТИСТИКА')
    print('===========================')
    print(f"Всего тренировок: {stats['total_workouts']}")
    print(f"Всего пользователей: {stats['total_users']}")
    print(f"Сожжено калорий: {stats['total_calories']}")
    print(f"Общее время: {stats['total_hours']:.1f} часов")
    print(f"Пройдено дистанции: {stats['total_distance']:.1f} км")
    print()
    return stats

def main():
    users = load_users_data('users.xml')
    workouts = load_workouts_data('workouts.xml')
    if not users or not workouts:
        return
    attach_workouts_to_users(users, workouts)
    get_stats(users, workouts)

if __name__ == '__main__':
    main()
