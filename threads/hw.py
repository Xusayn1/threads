import threading
import time
from random import randint
# 1 masala
# def greeting(name):
#     time.sleep(1)
#     print("Hello " + name)
#     print("Thread name:", threading.current_thread().name)
#
# thread1 = threading.Thread(target=greeting,args=('ali',), name='thread1')
# thread1.start()

# 2 masala
# def bye():
#     start_time = time.time()
#     readable_time = time.ctime(start_time)
#     print('Function start time:', readable_time)
#     print('thread name:', threading.current_thread().name)
#
# thread = threading.Thread(target=bye, name='thread2')
# thread.start()

# 3 masala
# def smth(n):
#     time.sleep(randint(1,3))
#     print('thread name:', threading.current_thread().name)
#     print(f'thread id: {n}')
#
# threads = []
# for t in range(5):
#     threads.append(threading.Thread(target=smth, args=(t,)))
#
# for t in threads:
#     t.start()
# for t in threads:
#     t.join()


# 4 masala
# result = []
# def square(x):
#     res = x*x
#     result.append(res)
#
#
# threads = []
# for i in range(5):
#     t = threading.Thread(target=square, args=(i,))
#     threads.append(t)
# for t in threads:
#     t.start()
# for t in threads:
#     t.join()
#
# print(result)
#
# # race condition bolishi mumkun


# 5 masala
def anything():
    for i in range(1,4):
        print('hello')
        print(f'thread name: {threading.current_thread().name} iteration: {i} ')
        time.sleep(1)

thread1 = threading.Thread(target=anything, name="thread1")
thread2 = threading.Thread(target=anything, name="thread2")
thread1.start()
thread2.start()


