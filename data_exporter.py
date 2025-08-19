import json
import os
from datetime import datetime
from typing import Dict, Any, List
import pandas as pd

class DataExporter:
    def __init__(self):
        self.export_dir = "exports"
        self._ensure_export_directory()
    
    def _ensure_export_directory(self):
        """Create export directory if it doesn't exist"""
        if not os.path.exists(self.export_dir):
            os.makedirs(self.export_dir)
    
    def export_to_json(self, bill_data: Dict[str, Any], filename: str = None) -> str:
        """Export bill data to JSON file"""
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"bill_data_{timestamp}.json"
            
            filepath = os.path.join(self.export_dir, filename)
            
            export_data = {
                "export_timestamp": datetime.now().isoformat(),
                "bill_data": bill_data,
                "version": "1.0"
            }
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, indent=2, ensure_ascii=False)
            
            return filepath
            
        except Exception as e:
            raise Exception(f"Error exporting to JSON: {str(e)}")
    
    def export_to_csv(self, bill_data: Dict[str, Any], filename: str = None) -> str:
        """Export bill data to CSV format"""
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"bill_data_{timestamp}.csv"
            
            filepath = os.path.join(self.export_dir, filename)
            
            # Prepare data for CSV export
            csv_data = []
            
            # Main bill information
            main_info = {
                "merchant_name": bill_data.get("merchant_name"),
                "date": bill_data.get("date"),
                "time": bill_data.get("time"),
                "total_amount": bill_data.get("total_amount"),
                "currency": bill_data.get("currency"),
                "tax_amount": bill_data.get("tax_amount"),
                "payment_method": bill_data.get("payment_method"),
                "receipt_number": bill_data.get("receipt_number"),
                "cashier": bill_data.get("cashier"),
                "store_location": bill_data.get("store_location")
            }
            
            # Add items
            items = bill_data.get("items", [])
            if items:
                for item in items:
                    item_row = main_info.copy()
                    item_row.update({
                        "item_name": item.get("name"),
                        "item_quantity": item.get("quantity"),
                        "item_unit_price": item.get("unit_price"),
                        "item_total_price": item.get("total_price")
                    })
                    csv_data.append(item_row)
            else:
                csv_data.append(main_info)
            
            # Create DataFrame and export
            df = pd.DataFrame(csv_data)
            df.to_csv(filepath, index=False, encoding='utf-8')
            
            return filepath
            
        except Exception as e:
            raise Exception(f"Error exporting to CSV: {str(e)}")
    
    def export_to_excel(self, bill_data: Dict[str, Any], filename: str = None) -> str:
        """Export bill data to Excel format"""
        try:
            if filename is None:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"bill_data_{timestamp}.xlsx"
            
            filepath = os.path.join(self.export_dir, filename)
            
            # Create Excel writer
            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                # Main bill information
                main_info = {
                    "Field": ["Merchant Name", "Date", "Time", "Total Amount", "Currency", 
                             "Tax Amount", "Payment Method", "Receipt Number", "Cashier", "Store Location"],
                    "Value": [
                        bill_data.get("merchant_name"),
                        bill_data.get("date"),
                        bill_data.get("time"),
                        bill_data.get("total_amount"),
                        bill_data.get("currency"),
                        bill_data.get("tax_amount"),
                        bill_data.get("payment_method"),
                        bill_data.get("receipt_number"),
                        bill_data.get("cashier"),
                        bill_data.get("store_location")
                    ]
                }
                
                main_df = pd.DataFrame(main_info)
                main_df.to_excel(writer, sheet_name='Bill Summary', index=False)
                
                # Items sheet
                items = bill_data.get("items", [])
                if items:
                    items_df = pd.DataFrame(items)
                    items_df.to_excel(writer, sheet_name='Items', index=False)
            
            return filepath
            
        except Exception as e:
            raise Exception(f"Error exporting to Excel: {str(e)}")
    
    def get_export_formats(self) -> List[str]:
        """Get available export formats"""
        return ["JSON", "CSV", "Excel"]
    
    def list_exports(self) -> List[str]:
        """List all exported files"""
        try:
            if not os.path.exists(self.export_dir):
                return []
            
            files = os.listdir(self.export_dir)
            return [f for f in files if f.endswith(('.json', '.csv', '.xlsx'))]
            
        except Exception as e:
            print(f"Error listing exports: {e}")
            return []
