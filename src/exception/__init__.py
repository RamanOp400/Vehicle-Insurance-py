import sys 
import logging 

def error_message_details(error: Exception, error_detail: sys):
    
    """
    extract detailed error information including  file name , file line and erro message 
    : param error : The exception that occured .
    :param error_detail : The sys module to access traceback details .
    :return : A formatted ror  meesgae str 

    """
    _,_, exc_tb = error_detail.exc_info()
    file_name = exc_tb.tb_frame.f_code.co_filename
    line_number = exc_tb.tb_lineno
    error_message = f"Error occured in python script name [{file_name}] line number [{line_number}] error message [{str(error)}]"
    logging.error(error_message)
    return error_message

class VehicleException(Exception):
    def __init__(self, error_message: Exception, error_detail: sys):
        super().__init__(error_message)
        self.error_message = error_message_details(error_message, error_detail=error_detail)

    def __str__(self):
        return self.error_message