import threading
import time
from random import randint


# def smth():
#     x = randint(1,10)
#     print(x)
#
# thread1 = threading.Thread(target=smth)
# thread1.start()

# def add(a, b):
#     i = 0
#     r = 0
#     while i < 1000:
#         r = a + b
#         i = i + 1
#     print(r)
#
#
# def subs(a, b):
#     i = 0
#     r = 0
#     while i < 1000:
#         r = a - b
#         i = i + 1
#
#     print(r)
#
#
# thread1 = threading.Thread(target=add, args=(2, 1))
# thread1.start()
# thread2 = threading.Thread(target=subs, args=(2, 1))
# thread2.start()


def nothing(n):
    print(f'nothing is special | {n} finished')

threads = []

for t in range(1,6):
    threads.append(threading.Thread(target=nothing, args=(t,) ))

for t in threads:
    t.start()

for t in threads:
    t.join()


