import logging

logging.basicConfig(level=logging.INFO, filename='log.log', filemode='w', format='Next massage: %(asctime)s - %(levelname)s - %(message)s', datefmt='%Y-%m-%d')
logger = logging.info('now')