import logging

formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

# Create a logger named "custom_logger"
logger = logging.getLogger("custom_logger")
logger.setLevel(logging.DEBUG)

# Create a StreamHandler and set the formatter
stream_handler = logging.StreamHandler()
stream_handler.setFormatter(formatter)

# Create a FileHandler and set the formatter
file_handler = logging.FileHandler("custom.log")
file_handler.setFormatter(formatter)

# Add the handlers to the logger
logger.addHandler(stream_handler)
logger.addHandler(file_handler)
