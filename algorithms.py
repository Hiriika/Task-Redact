"""Модуль с алгоритмами поиска и сортировки"""
def linear_search(tasks, query):
    checks = 0
    query = query.strip().lower()
    if not query:
        return []
    
    results = []
    
    for num, task in enumerate(tasks, start=1):
        checks += 1
        if (query in task["title"].lower() or
            query in task["description"].lower() or
            query in task["category"].lower()):
            results.append((num, task))
    return results, checks
    
def find_first(tasks, query):
    checks = 0
    query = query.strip().lower()
    if not query:
        return None
    
    for num, task in enumerate(tasks, start=1):
        checks += 1
        if (query in task["title"].lower() or
            query in task["description"].lower() or
            query in task["category"].lower()):
            return num, task, checks
    return None

def sort_by_title():
    pass

def sort_by_priority():
    pass

def bubble_sort_priority(tasks):
    result = tasks.copy()
    compatisons = 0
    swaps = 0
    n = len(result)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            compatisons += 1
            if result[j]["priority"] < result[j + 1]["priority"]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swaps += 1
                swapped = True
                if not swapped:
                    break
    return result, swaps, compatisons 