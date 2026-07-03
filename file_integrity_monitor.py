# Imports
import json
import os
import hashlib
from datetime import datetime
import time

# files predefined
folder = "monitored_files"
baseline_file = "baseline.json"

# Create Reports if not exists
if not os.path.exists("reports"):
    os.makedirs("reports")

# Automated Generation and Comaparision
try:
    while True:
        # Generate timestamp
        now = datetime.now()
        date_str = now.strftime("%d-%m-%y")
        time_str = now.strftime("%H:%M:%S")

        # counters
        total_files = 0
        unchanged_files = 0
        modified_files = 0
        new_files = 0
        deleted_files = 0

        # Calculate Hashes
        results = []
        hash_dict = {}

        print("\n===================================")
        print("Starting new scan...\n")

        # Calculating hashes
        file_list = os.listdir(folder)
        for filename in file_list:
            file_path = os.path.join(folder,filename)
            if os.path.isfile(file_path):
                with open(file_path,"rb")as file:
                    files_read = file.read()
                hash_convert = hashlib.sha256(files_read).hexdigest()
                total_files+=1
                os_file_name = os.path.basename(file.name)
                hash_dict[os_file_name] = hash_convert
            else:
                print(f"Skipped '{filename}' because it is not a file.")
        print("\nHash calculation completed....")

        # Checking if Baseline_file Exists
        if not os.path.exists(baseline_file):
            with open(baseline_file, "w") as file:
                json.dump(hash_dict, file, indent=4)
            print("Baseline created.")
        
        # Load latest baseline
        with open(baseline_file, "r") as file:
            data = json.load(file)

        # Comparing Hashes
        for filename,current_hash in hash_dict.items():
            if filename not in data:
                status = "New File"
                new_files+=1
            elif current_hash != data.get(filename):
                status = "Modified"
                modified_files+=1
            else:
                status = "Unchanged"
                unchanged_files+=1
            results.append({"filename":filename,"status":status})

        for filename in data:
            if filename not in hash_dict:
                status = "Deleted File"
                results.append({"filename":filename,"status":status})
                deleted_files+=1

        # Text Report generation
        with open("reports/integrity_report.txt","w")as file:
            file.write(f"=====================================================================\nFile Integrity Monitor Report\n=====================================================================\n\nScan Date : {date_str}\nScan Time : {time_str}\nMonitored Folders : {folder}\n\n-------------------------------------------------------------\nSCAN SUMMARY\n-------------------------------------------------------------\n\nTotal Files Scanned : {total_files}\n\nUnchanged Files : {unchanged_files}\n\nModified Files : {modified_files}\n\nNew Files Added : {new_files}\n\nDeleted Files : {deleted_files}\n\n-------------------------------------------------------------\nDETAILED RESULTS\n-------------------------------------------------------------\n\n")
            for result in results:
                file.write(f"{result['filename']} ----> {result['status']}\n\n")
            file.write("=====================================================================\nEnd Of Integrity Report\n=====================================================================")

        # Json Report Generation
        report = {
            "name":"File Integrity Monitor Report",
            "Scan_info":{
                "scan_date":date_str,
                "scan_time":time_str,
                "monitored_file":folder
            },
            "Summary":{
                "total_files":total_files,
                "unchanged_files":unchanged_files,
                "modified_files":modified_files,
                "new_files":new_files,
                "deleted_files":deleted_files
            },
            "detailed_info":results
        }
        with open("reports/integrity_report.json","w")as json_file:
            json.dump(report,json_file,indent=4)
        
        # Ask users to update 
        changes_detected = modified_files > 0 or new_files > 0 or deleted_files > 0
        if changes_detected:
            choice = input("\nDo you want to update the baseline? (y/n): ").lower()
            if choice == "y":
                with open(baseline_file, "w") as file:
                    json.dump(hash_dict, file, indent=4)
                print("Baseline updated.")
            else:
                print("Baseline unchanged.")
        else:
            print("No changes detected")
            

        print("Reports generated successfully.")
        print("Scan Completed.")
        print("Waiting 10 seconds for next scan...")

        time.sleep(10)
except KeyboardInterrupt:
    print("\nMonitoring stopped ")