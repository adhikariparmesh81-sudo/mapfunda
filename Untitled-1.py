"""# Multi tasking Cocept

#  1. Process Based / heavy weight= seperate memory more memory ex -os
#  2. Thread Based  / light weight =sequesce of the program is called ex -In ms word different cmd like spell and grammar checker/ Multithreading/ internally run in one processes
internally run in one processes



Function are not treads

no same modules

# Uses of Multithreading  

# Time complexity Low"""


import threading
import time
def fun(sec):
    print(f"Sleeping for {sec}")
    time.sleep(sec)

"""fun(5)
fun(3)"""

t1=threading.Thread(target=fun, args=[5])
t2=threading.Thread(target=fun, args=[3])


t1.start()
t2.start()