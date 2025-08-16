from loguru import logger
from functools import wraps

logger.add(
    'info.log',
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {module}:{function}:{line} - {message}",
    level="INFO",
    rotation="10 MB",
    retention="30 days"
)
logger.info("***** Logging has started *****")

def log(func):
    """
    A decorator function to log information about function calls and their results.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        """
        The wrapper function that logs function calls and their results.
        """
        logger.info(f"Running {func.__name__} with args: {args}, kwargs: {kwargs}")
        try:
            result = func(*args, **kwargs)
            logger.info(f"Finished {func.__name__} with result: {result}")

        except Exception as e:
            logger.error(f"Error occurred in {func.__name__}: {e}")
            raise

        else:
            return result

    return wrapper
