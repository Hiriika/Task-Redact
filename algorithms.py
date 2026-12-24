"""Модуль с алгоритмами поиска и сортировки"""
def linear_search(tasks, query):
    checks = 0
    query = query.strip().lower()
    if not query:
        return [], checks
    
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
        return None, checks
    
    for num, task in enumerate(tasks, start=1):
        checks += 1
        if (query in task["title"].lower() or
            query in task["description"].lower() or
            query in task["category"].lower()):
            return (num, task), checks
    return None, checks

def sort_by_title(tasks):
    return sorted(tasks, key=lambda task: task["title"].strip().lower())

def sort_by_priority(tasks):
    return sorted(tasks, key=lambda task: task["priority"], reverse=True)

def bubble_sort_priority(tasks):
    result = tasks.copy()
    comparisons = 0
    swaps = 0
    n = len(result)
    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            comparisons += 1
            if result[j]["priority"] < result[j + 1]["priority"]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swaps += 1
                swapped = True
        if not swapped:
            break
    return result, comparisons, swaps
