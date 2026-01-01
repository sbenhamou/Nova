import logging


class LogGen:
    @staticmethod
    def loggen():
        FORMAT = '%(asctime)s: %(levelname)s: %(message)s'
        for handler in logging.root.handlers[:]:
            logging.root.removeHandler(handler)
        logging.basicConfig(filename="C:\\Automation\\Nova\\Logs\\automation.log",
                            format=FORMAT, datefmt='%d/%m/%Y %I:%M:%S')
        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger