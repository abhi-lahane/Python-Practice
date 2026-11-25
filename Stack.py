l = []
while True:
  c = int(input('''
    1 push Element
    2 pop Element
    3 peek Element
    4 display Element
    5 break
  '''))
  if c == 1:
    n = input("Enter the value :")
    l.append(n)
    print(l)
  elif c == 2:
    if len(l) == 0:
      print("Empty stack :")
    else:
      p = l.pop()
      print(p)
      print(l)
  elif c == 3:
    if len(l) == 0:
      print("Empty stack :")
    else:
      print("peek element :",l[-1])
  elif c == 4:
    print("display stack :",l)
  else:
    break