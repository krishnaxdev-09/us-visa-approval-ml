from us_visa.logger import logging
from us_visa.exception import USvisaException
import sys
try:
    # Some code that might raise an exception
    a = 1 / 0  # This will raise a ZeroDivisionError
except Exception as e:
    raise USvisaException(e,sys)

logging.info("Welcome to the US Visa Application Logger!")