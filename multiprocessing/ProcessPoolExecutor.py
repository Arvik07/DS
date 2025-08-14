## Multiprocessing with ProcessPoolExecutor

from concurrent.futures import ProcessPoolExecutor
import time

def print_number(number):
    time.sleep(1)
    return f"Number :{number}"

numbers=[1,2,3,4,5,6,7,8,9,0]

if __name__ == "__main__" :
    t1=time.time()
    with ProcessPoolExecutor(max_workers=3) as executor:
        results = executor.map(print_number,numbers)
        
    for result in results:  
        print(result)
    t2=time.time()

    print(t2-t1)