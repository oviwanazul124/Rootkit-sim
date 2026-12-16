#====================================================================================================
#
#                                  config.ini support system
#  Date: 16-12-2026
#  Charge: config.ini read system
#
#====================================================================================================

import configparser

config = configparser.ConfigParser()

try:
    config.read('config.ini')
except configparser.Error as e:
    exit(1)

def configGet(sectionC, optionC):
    value = config.get(sectionC, optionC)
    return value