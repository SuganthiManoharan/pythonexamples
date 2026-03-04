def selection_sort(array,asc):
    S =[]
    for _ in range(len(array)):
        tmp = array[0]
        for i  in range(1,len(array)):            
            if asc:
                if array[i]<tmp:
                    tmp = array[i]
            else:
                if array[i]>tmp:
                    tmp = array[i]
        S.append(tmp)
        array.remove(tmp)
    return S

selection_sorted_array_asc = selection_sort([64, 25, 12, 22, 11], True)

