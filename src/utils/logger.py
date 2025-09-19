import logging, os
os.makedirs('logs', exist_ok=True)
logging.basicConfig(filename='logs/bot.log', level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
def info(msg):
    logging.info(msg); print(msg)
def error(msg):
    logging.error(msg); print('ERROR:', msg)
