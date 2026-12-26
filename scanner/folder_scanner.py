# scanner/folder_scanner.py
import os
from extractors.core_parsers import Extractors

class ShroudedScanner:
    def __init__(self, callback_on_item, callback_finished, scan_state):
        self.callback_on_item = callback_on_item
        self.callback_finished = callback_finished
        self.scan_state = scan_state

    def scan_target(self, target_paths):
        """
        Recursively unpacks files from folders, subfolders, and individual files.
        """
        resolved_files = []
        
        # 👑 RECURSIVE SUBFOLDER TRAVERSAL
        for path in target_paths:
            path = path.strip('{}') # Remove potential Tcl list formatting
            if os.path.isdir(path):
                for root, _, files in os.walk(path):
                    for file in files:
                        resolved_files.append(os.path.join(root, file))
            elif os.path.isfile(path):
                resolved_files.append(path)

        total_items = len(resolved_files)
        
        for idx, file_path in enumerate(resolved_files, start=1):
            if self.scan_state.get("stop_requested", False):
                break

            parsed_data = Extractors.parse_file(file_path)
            if parsed_data and self.callback_on_item:
                self.callback_on_item(parsed_data, idx, total_items)

        if self.callback_finished:
            self.callback_finished(aborted=self.scan_state.get("stop_requested", False))