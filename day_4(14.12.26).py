"""
l=[5,6,7,11,8,9,10,17]

#01
t=l[0]
for i in range(len(l)):
    if i==len(l)-1:
        l[i]=t
    else:
        l[i]=l[i+1]
print(l)

#02
t=l[len(l)-1]
for i in range(len(l)-1,-1,-1):
        l[i]=l[i-1]
l[0]=t
print(l)

#03
p=int(input())
t=l[p]
for i in range(len(l)-1):
    if i>p:
        l[i]=l[i+1]
l[len(l)-1]=t
print(l)

#04  replacing to left
p=int(input())
t=l[p] 
for i in range(p,-1,-1):
    l[i]=l[i-1]
l[0]=t
print(l)

#05 - replacing with positions
l=[2,5,7,9,6,7,3]
p1=int(input())
p2=int(input())
t1=l[p1] 
t2=l[p2]
for i in range(len(l)):
    if i == p1:
      l[p1]=t2
      l[p2]=t1
      break
print(l)

#06
#07 stack

def push(x, t, l):
    t += 1
    l.append(x)
    return t, l
def pop(t, l):
    if t == -1:
        print("Stack is Empty")
    else:
        print("Popped element:", l[t])
        l.pop()
        t -= 1
    return t, l

def display(t, l):
    if t == -1:
        print("Stack is Empty")
    else:
        for i in range(t + 1):
            print(l[i], end=' ')
        print()

def seek(t, l):
    if t == -1:
        print("Stack is Empty")
    else:
        print("Top element:", l[t])

def top(t):
    print("Top index:", t)

def remove(x, t, l):
    if t == -1:
        print("Stack is Empty")
        return t, l
    y = -1
    for i in range(t + 1):
        if l[i] == x:
            y = i
            break
    if y == -1:
        print("Element not found")
    else:
        l.pop(y)
        t -= 1
        print("Element removed:", x)
    return t, l
    
n = int(input("Enter number of operations: "))
l = []
t = -1
for i in range(n):
    print("\n1.Push")
    print("2.Pop")
    print("3.Display")
    print("4.Seek")
    print("5.Top")
    print("6.Remove")
    ch = int(input("Enter choice: "))
    if ch == 1:
        x = int(input("Enter element: "))
        t, l = push(x, t, l)
    elif ch == 2:
        t, l = pop(t, l)
    elif ch == 3:
        display(t, l)
    elif ch == 4:
        seek(t, l)
    elif ch == 5:
        top(t)
    elif ch == 6:
        x = int(input("Enter element to remove: "))
        t, l = remove(x, t, l)
    else:
        print("Invalid Choice")
#01 - Queue

def enque(l, n, r):
    r += 1
    l.append(n)
    return r

def dequeue(l, f, r):
    if f > r:
        print("Empty Queue")
        return f
    else:
        print("Deleted:", l[f])
        f += 1
        return f

def display(l, f, r):
    if f > r:
        print("Empty Queue")
    else:
        for i in range(f, r + 1):
            print(l[i], end=" ")
        print()

def rear(l, f, r):
    if f > r:
        print("Empty Queue")
    else:
        print(l[r])

def front(l, f, r):
    if f > r:
        print("Empty Queue")
    else:
        print(l[f])

def remove(l, p, f, r):
    if f > r:
        print("Empty Queue")
        return f, r
    if p < f or p > r:
        print("Invalid Position")
        return f, r
    for i in range(p, r):
        l[i] = l[i+1]
    r -= 1
    return f, r

l = []
n = int(input("Enter number of operations: "))

f, r = 0, -1

for i in range(n):

    print("\n1.Enqueue")
    print("2.Dequeue")
    print("3.Display")
    print("4.Remove")
    print("5.Rear")
    print("6.Front")
    o = input("Enter operation: ")
    if o[0] == '1':
        r = enque(l, int(o[1:]), r)
    elif o[0] == '2':
        f = dequeue(l, f, r)
    elif o[0] == '3':
        display(l, f, r)
    elif o[0] == '4':
        p = int(o[1:])
        f, r = remove(l, p, f, r)
    elif o[0] == '5'
        rear(l, f, r)
    elif o[0] == '6':
        front(l, f, r)
    else:
        print("Invalid Operation")

"""
#01 - stack using queue(FIFO)
#02 - queue using stack(LIFO)
#01 - infix to postfix
s = "a*b/c+d-e"
d = {'-': 1, '+': 1, '*': 2, '/': 2, '^': 3}
r = ''
t = []
for i in range(len(s)):
    if s[i].isalpha():
        r += s[i]
    elif s[i] == '(':
        t.append(s[i])
    elif s[i] == ')':
        while t and t[-1] != '(':
            r += t.pop()
        t.pop()
    else:
        while t and t[-1] != '(' and d[t[-1]] >= d[s[i]]:
            r += t.pop()
        t.append(s[i])
while t:
    r += t.pop()
print(r)


