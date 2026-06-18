import os
from typing import List, Dict, Any
import openpyxl
from core.utils.logger import log

class ExcelHandler:
    """
    Utility to read and write Excel data files (.xlsx) using openpyxl.
    """
    def __init__(self, file_path: str):
        self.file_path = os.path.abspath(file_path)

    def read_sheet_data(self, sheet_name: str = None) -> List[Dict[str, Any]]:
        """
        Reads Excel rows from a sheet and returns them as a list of dicts.
        The first row is assumed to be the header row containing keys.
        """
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"Excel file not found at: {self.file_path}")
        
        results = []
        try:
            workbook = openpyxl.load_workbook(self.file_path, data_only=True)
            sheet = workbook[sheet_name] if sheet_name else workbook.active
            
            rows = list(sheet.rows)
            if not rows:
                return []
                
            headers = [cell.value for cell in rows[0]]
            
            for row in rows[1:]:
                row_data = {}
                for col_idx, cell in enumerate(row):
                    header_name = headers[col_idx]
                    if header_name is not None:
                        row_data[header_name] = cell.value
                results.append(row_data)
                
            workbook.close()
            return results
        except Exception as e:
            log.error(f"Failed to read Excel file {self.file_path}: {e}")
            raise

    def write_sheet_data(self, data: List[Dict[str, Any]], sheet_name: str = None) -> None:
        """
        Writes a list of dictionaries to an Excel sheet.
        Creates a new workbook if the file does not exist.
        """
        try:
            if os.path.exists(self.file_path):
                workbook = openpyxl.load_workbook(self.file_path)
            else:
                workbook = openpyxl.Workbook()
                # Remove default sheet if we are setting custom sheet name
                if sheet_name and sheet_name != workbook.active.title:
                    workbook.remove(workbook.active)
            
            if sheet_name:
                if sheet_name in workbook.sheetnames:
                    sheet = workbook[sheet_name]
                    sheet.delete_rows(1, sheet.max_row + 1)
                else:
                    sheet = workbook.create_sheet(sheet_name)
            else:
                sheet = workbook.active

            if not data:
                workbook.save(self.file_path)
                workbook.close()
                return

            # Write headers
            headers = list(data[0].keys())
            sheet.append(headers)

            # Write rows
            for entry in data:
                row_values = [entry.get(h) for h in headers]
                sheet.append(row_values)

            workbook.save(self.file_path)
            workbook.close()
            log.info(f"Successfully wrote {len(data)} rows to Excel file: {self.file_path}")
        except Exception as e:
            log.error(f"Failed to write Excel file {self.file_path}: {e}")
            raise
