#!/usr/bin/env python
# coding: utf-8

#IS211_Assignment2 - Week 2

from typing import Dict, Tuple

import argparse
import csv
import logging
from datetime import datetime, date
from urllib.request import urlopen
import sys
from typing import Dict, Tuple

#Part2 - Download the Data

def downloadData(url: str) -> str:
    with urlopen(url) as resp:
        return resp.read().decode("utf-8")
    
import logging
from datetime import datetime, date
import csv
from typing import Dict, Tuple

def configure_logging(log_path: str = "error.log") -> None:
    logger = logging.getLogger("assignment2")
    logger.setLevel(logging.ERROR)
    
    if not logger.handlers:
        fh = logging.FileHandler(log_path, mode="w", encoding="utf-8")
        fh.setLevel(loggin.ERROR)
        fh.setFormatter(logging.Formatter("%(message)s"))
        logger.addHandler(fh)

#Part3 - Process Data

from typing import Dict, Tuple
from datetime import datetime, date
import csv
import logging

def processData(file_contents: str) -> Dict[int, Tuple[str, date]]:
    #Process CSV text, line by line, returning a dict mapping:
    #id -> (name, birthday_date)
    logger = logging.getLogger("assignment2")
    personData: Dict[int, Tuple[str, date]] = {}
    reader = csv.DictReader(file_contents.splitlines())
    
    for line_num, row in enumerate(reader, start=2):
        raw_id = (row.get("id") or "").strip()
        name = (row.get("name") or "").strip()
        bday_str = (row.get("birthday") or "").strip()
        
        date_formats = ["%d/%m/%Y", "%m/%d/%Y", "%Y-%m-%d"]
        parsed = None
        for fmt in date_formats:
            try:
                parsed = datetime.strptime(bday_str, fmt).date()
                break
            except Exception:
                continue
        if parsed is None:
            logger.error(f"Error processing line #{line_num} for ID #{raw_id}")
            continue
        
        try:
            pid = int(raw_id)
            personData[pid] = (name, parsed)
        except Exception:
            # log exactly as required by the spec
            logger.error(f"Error processing line #{line_num} for ID #{raw_ID}")
    return personData
    
#Part4 - Display / User Input Helper

def displayPerson(pid: int, personData: Dict[int, Tuple[str, date]]) -> None:
    info = personData.get(pid)
    if not info:
        print("No user found with that id")
        return
    name, bday = info
    print(f"Person #{pid} is {name} with a birthday of {bday.isoformat()}")

    
#Logging configuration

def configure_logging(log_path: str = "error.log") -> None:
    logger = logging.getLogger("assignment2")
    logger.setLevel(logging.ERROR)
    
    if not logger.handlers:
        fh = logging.FileHandler(log_path, mode="w", encoding="utf-8")
        fmt = logging.Formatter("%(message)s")
        fh.setFormatter(fmt)
        fh.setLevel(logging.ERROR)
        logger.addHandler(fh)

#Part5 - Putting it Together

def main() -> None:
    import os
    import logging
    parser = argparse.ArgumentParser(description="Process a CSV of people and birthdays.")
    parser.add_argument("--url", required=True, help="URL to the CSV file")
    args = parser.parse_args()
    
    try:
        csv_text = downloadData(args.url)
    except Exception as e:
        print(f"Error retrieving data from URL: {e}")
        sys.exit(1)
    
# Configure logger
    import os, logging

    configure_logging("error.log")
    logging.getLogger("assignment2").error("TEST LOG LINE")
    print("Log path:", os.path.abspath("error.log"))

# Process data into dict

    personData = processData(csv_text)
    
    print(f"Loaded {len(personData)} valid records.")

# Interactive lookup

    while True:
        try:
            user_input = input("Please enter and ID to lookup (<=0 to exit): ").strip()
            pid = int(user_input)
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue
            
        if pid <= 0:
            break
            
        displayPerson(pid, personData)
    
if __name__ == "__main__":
    main()