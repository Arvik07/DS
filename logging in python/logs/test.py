from logger import logging

def add(a,b):
    logging.debug("Addition operation is taking place")
    return a+b
logging.debug("Addition operation performed successfully")
add(34,8)