"""Модуль с алгоритмами поиска и сортировки"""

def linear_search(tasks, query):
    checks = 0
    query = query.strip().lower()
    if not query:
        return [], checks
    
    results = []
    
    for num, task in enumerate(tasks, start=1):
        checks += 1
        if (query in task.title.lower() or
            query in task.description.lower() or
            query in task.category.lower()):
            results.append((num, task))
    return results, checks
    
def find_first(tasks, query):
    checks = 0
    query = query.strip().lower()
    if not query:
        return None, checks
    
    for num, task in enumerate(tasks, start=1):
        checks += 1
        if (query in task.title.lower() or
            query in task.description.lower() or
            query in task.category.lower()):
            return (num, task), checks
    return None, checks

def sort_by_title(tasks):
    return sorted(tasks, key=lambda task: task.title.strip().lower())

def sort_by_priority(tasks):
    return sorted(tasks, key=lambda task: task.priority, reverse=True)

