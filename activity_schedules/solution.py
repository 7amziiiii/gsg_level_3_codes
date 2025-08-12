n = int(input())
count = 0
def recur(day, curr: list):
    if day == n:
        print(*curr)
        global count
        count+=1
        return
    
    A = curr.copy()
    A.append("Football")
    B = curr.copy()
    B.append("Running")
    C = curr.copy()
    C.append("Swimming")
    
    if day == 0:
        recur(day + 1, A)
        recur(day + 1, B)
        recur(day + 1, C)
    elif curr[-1] == "Football":
        recur(day + 1, B)
        recur(day + 1, C)
    elif curr[-1] == "Running":
        recur(day + 1, A)
        recur(day + 1, C)
    elif curr[-1] == "Swimming":
        recur(day + 1, A)
        recur(day + 1, B)
        
recur(0,[])
print("COUNT: ",count)