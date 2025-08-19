import os
import json
import base64
from typing import Dict, Any, Optional
import openai
from PIL import Image

class BillParser:
    def __init__(self, openai_api_key: str):
        self.openai_client = openai.OpenAI(api_key=openai_api_key)
        

    def parse_bill_with_gpt(self, image_path: str) -> Dict[str, Any]:
        """Parse bill using GPT-4o"""
        try:
            with open(image_path, 'rb') as image_file:
                image_data = base64.b64encode(image_file.read()).decode('utf-8')
            
            prompt = """
            Analyze this bill/receipt image and extract the following information in JSON format:
            {
                "merchant_name": "Name of the store/merchant",
                "date": "Date of purchase (YYYY-MM-DD format)",
                "time": "Time of purchase (HH:MM format)",
                "total_amount": "Total amount paid (numeric value)",
                "currency": "Currency used (e.g., USD, EUR, INR)",
                "items": [
                    {
                        "name": "Item name",
                        "quantity": "Quantity purchased",
                        "unit_price": "Price per unit",
                        "total_price": "Total price for this item"
                    }
                ],
                "tax_amount": "Tax amount if available",
                "payment_method": "Payment method used",
                "receipt_number": "Receipt/transaction number",
                "cashier": "Cashier name if available",
                "store_location": "Store location if available"
            }
            
            Extract all available information accurately. If any field is not available, use null.
            """
            
            response = self.openai_client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{image_data}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=1000,
                temperature=0.1
            )
            
            # Parse the response
            content = response.choices[0].message.content
            # Extract JSON from the response
            json_start = content.find('{')
            json_end = content.rfind('}') + 1
            json_str = content[json_start:json_end]
            
            parsed_data = json.loads(json_str)
            return parsed_data
            
        except Exception as e:
            print(f"Error parsing bill with GPT: {e}")
            return {}
    
    def validate_extraction(self, extracted_data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate and clean extracted data"""
        validated_data = extracted_data.copy()
        
        # Validate required fields
        required_fields = ['merchant_name', 'total_amount', 'date']
        for field in required_fields:
            if field not in validated_data or not validated_data[field]:
                validated_data[field] = None
        
        # Clean numeric values
        if validated_data.get('total_amount'):
            try:
                # Remove currency symbols and convert to float
                amount_str = str(validated_data['total_amount'])
                amount_str = ''.join(c for c in amount_str if c.isdigit() or c in '.-')
                validated_data['total_amount'] = float(amount_str)
            except:
                validated_data['total_amount'] = None
        
        # Validate items
        if validated_data.get('items'):
            for item in validated_data['items']:
                if isinstance(item, dict):
                    for key in ['quantity', 'unit_price', 'total_price']:
                        if key in item and item[key]:
                            try:
                                item[key] = float(str(item[key]).replace(',', ''))
                            except:
                                item[key] = None
        
        return validated_data
