import openai
from typing import Dict, Any, List
import json

class ConversationalAssistant:
    def __init__(self, openai_api_key: str):
        self.openai_client = openai.OpenAI(api_key=openai_api_key)
        self.conversation_history = []
        self.bill_data = None
        
    def chat(self, user_message: str) -> str:
        """Handle general chat conversations"""
        try:
            self.conversation_history.append({"role": "user", "content": user_message})
            
            system_prompt = """
            You are a helpful AI assistant for a Bill Analytics Dashboard platform. 
            You can help users with:
            1. General questions about the platform and its features
            2. Bill parsing and analysis functionality
            3. Data export options (JSON, CSV, Excel)
            4. Information querying from parsed bills
            5. Troubleshooting and guidance
            
            Key features of this platform:
            - Bill Parser: Upload bill images and extract structured data
            - Chat Assistant: Get help and ask questions (this feature)
            - Data Export: Export parsed bill data in various formats
            - Information Query: Ask specific questions about bill data
            
            Be friendly, helpful, and informative. Provide clear, step-by-step instructions when needed.
            If you don't know something, politely say so and suggest alternatives.
            Always encourage users to try the different features of the platform.
            """
            
            messages = [{"role": "system", "content": system_prompt}] + self.conversation_history[-10:]
            
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=500,
                temperature=0.7
            )
            
            assistant_response = response.choices[0].message.content
            self.conversation_history.append({"role": "assistant", "content": assistant_response})
            
            return assistant_response
            
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.conversation_history.append({"role": "assistant", "content": error_msg})
            return error_msg
    
    def query_bill_data(self, question: str, bill_data: Dict[str, Any]) -> str:
        """Answer questions based on parsed bill data"""
        try:
            if not bill_data:
                return "I don't have any bill data to analyze. Please upload a bill image first."
            
            # Create context from bill data
            bill_context = json.dumps(bill_data, indent=2)
            
            prompt = f"""
            Based on this bill data, answer the question:
            
            Bill Data: {bill_context}
            Question: {question}
            
            User Question: {question}
            
            Provide a clear, accurate answer based only on the information available in the bill data.
            If the information is not available in the bill, say so clearly.
            """
            
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful assistant that analyzes bill data and provides insights."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.3
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"Error analyzing bill data: {str(e)}"
    
    def get_bill_insights(self, bill_data: Dict[str, Any]) -> str:
        """Generate insights from bill data"""
        try:
            if not bill_data:
                return "No bill data available for analysis."
            
            bill_context = json.dumps(bill_data, indent=2)
            
            prompt = f"""
            Analyze this bill data and provide insights:
            
            {bill_context}
            
            Provide insights such as:
            1. Spending patterns
            2. Item categories
            3. Payment method analysis
            4. Time and date patterns
            5. Any anomalies or interesting observations
            
            Format your response in a clear, structured manner.
            """
            
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert financial analyst providing insights from bill data."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=400,
                temperature=0.4
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"Error generating insights: {str(e)}"
    
    def clear_conversation(self):
        """Clear conversation history"""
        self.conversation_history = []
        self.bill_data = None
