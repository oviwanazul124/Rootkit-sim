#====================================================================================================
#
#                                  JSON import system
#  Date: 16-12-2026
#  Charge: File dedicated to import JSON files
#
#====================================================================================================

# Import

from utils.ConfigINI.config import configGet
import json

# Main fuction

def readJSON():
    try:
        with open("languages/" + configGet('baseConfig', 'language') + ".json", mode="r", encoding="utf-8") as read_file:
            translations = json.load(read_file)
            return translations
    except FileNotFoundError:
            print("There was an error please check the log for more info")
            exit(1)
    except json.JSONDecodeError as e:
         
         print("There was an error please check the log for more info")
         exit(1)
    except KeyError as e:
         print("There was an error please check the log for more info")
         exit(1)