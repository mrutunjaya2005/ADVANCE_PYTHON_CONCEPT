# TOPIC_MULTITHREADING_MULTIPROCESSING_ASYCHRONOUS_FUNCTION
# MULTITHREADING
import threading
import time

# SINGLE THREADING
# EXAMPLE---1
'''def sam(n):
    time.sleep(n)
    print(f"Program rested for {n} seconds")
sam(4)
sam(2)
sam(5)
'''
# MULTITHREADING
'''t1 = threading.Thread(target = sam,args =[4])
t2 = threading.Thread(target = sam,args =[2])
t3 = threading.Thread(target = sam,args =[5])
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
'''

# EXAMPLE---2
'''def add(a,b):
    print(a+b)
def sam1(n):
    for i in range(n):
        print(i)
t4 = threading.Thread(target = add,args = [10,25])
t5 = threading.Thread(target = sam1,args = [21])
t6 = threading.Thread(target = sam,args = [5])
t4.start()
t5.start()
t6.start()
t4.join()
t5.join()
t6.join()
'''