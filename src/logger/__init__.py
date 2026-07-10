import logging
import os 
from logging.handlers import RotatingFileHandler
from from_root import from_root
from datetime import datetime

# constants for long config 
Log_dir = "logs"
Log_file = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"
max_log_size = 5 * 1024 * 1024  # 5 MB
backup_count = 5  # Number of backup log files to keep are 5 

# lets construct the log files path 
file_path = os.path.join(from_root(), Log_dir)
os.makedirs(file_path, exist_ok=True)
file_path = os.path.join(file_path, Log_file)


def configure_logger():
    """
    Configure the logger to write logs to a file with rotation and also console.
    """
    # create our logger 
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)

    # Define a formatter for log messages
    formating = logging .Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    
    # file handler for writing logs 
    file_handler = RotatingFileHandler(file_path, maxBytes=max_log_size, backupCount=backup_count)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formating)

    # console handler for printing logs to console
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)
    console_handler.setFormatter(formating)

    # add handlers to the logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
configure_logger()