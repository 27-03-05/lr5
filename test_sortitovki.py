import pytest


#пузырьковая сортировка

def bubble_sort(a):  
    flag = True
    swap = 0   
    while flag:   
        flag=False
        for i in range(len(a) - 1):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                flag = True    
    return a

def test_bubble_sort():
    a = [1, 4, 3, 7, 2]
    b = [1, 2, 5, 7, 3]
    

#cортировка вставками
def insertion_sort(a):  
    for i in range(1, len(a)):
        item_to_insert = a[i]
        j = i - 1
        while j >= 0 and a[j] > item_to_insert:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = item_to_insert   
    return a
def test_insertion_sort():
    a = [1, 4, 5, 6, 7]
    b = [1, 4, 6, 2, 3]


#сортировка выборкой
def selection_sort(a):  
   
    for i in range(len(a)):
       lowest_value_index = i
       for j in range(i + 1, len(a)):
            if a[j] < a[lowest_value_index]:
                lowest_value_index = j
       
       a[i], a[lowest_value_index] = a[lowest_value_index], a[i]
    return a

def test_selection_sort():
    a = [1, 2, 3, 6, 9]
    b = [1, 2, 6, 8, 9]

  
