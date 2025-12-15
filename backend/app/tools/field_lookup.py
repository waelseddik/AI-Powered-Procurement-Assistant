"""
Field dictionary lookup tool for MongoDB chatbot.
"""
from typing import List
from pydantic import BaseModel, Field
from langchain_core.tools import tool


# --- FIELD DICTIONARY DATA ---
FIELD_DICTIONARY = {
    "Creation Date": {
        "description": "System Date when the record was created",
        "type": "Date",
        "example": "2023-05-15T00:00:00Z",
        "notes": "Primarily used for fiscal year calculations. Format: datetime object in MongoDB"
    },
    "Purchase Date": {
        "description": "Date of purchase order is entered by the user. Can be back-dated",
        "type": "Date",
        "example": "2023-05-10T00:00:00Z",
        "notes": "User-entered date, may differ from Creation Date"
    },
    "Fiscal Year": {
        "description": "Fiscal year derived from creation date (July 1 - June 30)",
        "type": "String",
        "example": "2022-2023",
        "notes": "State of California fiscal year format"
    },
    "LPA Number": {
        "description": "Leveraged Procurement Agreement (Contract) Number. If present, amount is contract spend",
        "type": "String",
        "example": "LPA-12345",
        "notes": "Also known as Contract Number"
    },
    "Purchase Order Number": {
        "description": "Unique identifier for the purchase order (per department)",
        "type": "String",
        "example": "PO-98765",
        "notes": "Numbers are not unique across departments"
    },
    "Requisition Number": {
        "description": "Requisition identifier",
        "type": "String",
        "example": "REQ-54321",
        "notes": "Numbers are not unique across departments"
    },
    "Acquisition Type": {
        "description": "Broad category of acquisition",
        "type": "String",
        "example": "IT Goods, Non-IT Services, IT Services, Non-IT Goods",
        "notes": "Four main types: IT Goods, IT Services, Non-IT Goods, Non-IT Services"
    },
    "Sub-Acquisition Type": {
        "description": "Specific sub-category of acquisition",
        "type": "String",
        "example": "Hardware, Software License, Consulting",
        "notes": "Depends on the Acquisition Type selected"
    },
    "Acquisition Method": {
        "description": "Method used to make the purchase",
        "type": "String",
        "example": "Competitive Bid, Sole Source, Small Business",
        "notes": "See supplemental acquisition method document"
    },
    "Sub-Acquisition Method": {
        "description": "Specific sub-method used",
        "type": "String",
        "example": "RFP, RFQ, Informal Bid",
        "notes": "Depends on the Acquisition Method selected"
    },
    "Department Name": {
        "description": "Name of the purchasing department",
        "type": "String",
        "example": "Department of Technology, CalHR, Caltrans",
        "notes": "Normalized field"
    },
    "Supplier Code": {
        "description": "Unique identifier for the supplier",
        "type": "Int32/Int64",
        "example": "1005234",
        "notes": "Normalized field, numeric identifier"
    },
    "Supplier Name": {
        "description": "Name of the supplier entered at registration",
        "type": "String",
        "example": "Acme Corporation, Tech Solutions Inc",
        "notes": "As entered by supplier during state registration"
    },
    "Supplier Qualifications": {
        "description": "List of supplier certifications (SB, DVBE, SBE, NP, MB)",
        "type": "Array<String>",
        "example": '["SB", "DVBE"]',
        "notes": "Small Business (SB), Disabled Veteran (DVBE), Small Business Enterprise (SBE), Non-Profit (NP), Micro-Business (MB). Not mutually exclusive"
    },
    "Supplier Zip Code": {
        "description": "Zip code of the supplier",
        "type": "String",
        "example": "94102, 90210",
        "notes": "5-digit zip code"
    },
    "CalCard": {
        "description": "Indicates if a State credit card was used",
        "type": "Boolean",
        "example": "true, false",
        "notes": "Converted from YES/NO to boolean values"
    },
    "Item Name": {
        "description": "Name of the item purchased",
        "type": "String",
        "example": "Laptop Computer, Office Chairs, Consulting Services",
        "notes": "Short item name/title"
    },
    "Item Description": {
        "description": "Detailed description of the item",
        "type": "String",
        "example": "Dell Latitude 5520 15-inch laptop with 16GB RAM",
        "notes": "Full text description of purchase"
    },
    "Quantity": {
        "description": "Quantity of items purchased",
        "type": "Double",
        "example": "5.0, 100.5, 1.0",
        "notes": "Floating point number, allows fractional quantities"
    },
    "Unit Price": {
        "description": "Price per individual unit",
        "type": "Double",
        "example": "1299.99, 45.50",
        "notes": "Currency symbols and commas removed during ETL"
    },
    "Total Price": {
        "description": "Total cost (Quantity × Unit Price). Does not include taxes or shipping",
        "type": "Double",
        "example": "6499.95, 4550.00",
        "notes": "Primary field for financial aggregations"
    },
    "Classification Codes": {
        "description": "Raw UNSPSC codes (may contain multiple)",
        "type": "Array<String>",
        "example": '["43211508", "43211509"]',
        "notes": "United Nations Standard Products and Services Code v.14"
    },
    "Normalized UNSPSC": {
        "description": "Primary 8-digit UNSPSC code for the entire purchase order",
        "type": "Int32/Int64",
        "example": "43211508",
        "notes": "First 8 digits of classification code"
    },
    "Commodity Title": {
        "description": "Title associated with the UNSPSC code",
        "type": "String",
        "example": "Notebook computers",
        "notes": "Based on 8-digit Normalized UNSPSC from unspsc.org"
    },
    "Class": {
        "description": "UNSPSC Class number (first 6 digits)",
        "type": "Int32/Int64",
        "example": "432115",
        "notes": "UNSPSC hierarchy level"
    },
    "Class Title": {
        "description": "Title associated with the UNSPSC Class",
        "type": "String",
        "example": "Computers",
        "notes": "Based on UNSPSC classification"
    },
    "Family": {
        "description": "UNSPSC Family number (first 4 digits)",
        "type": "Int32/Int64",
        "example": "4321",
        "notes": "UNSPSC hierarchy level"
    },
    "Family Title": {
        "description": "Title associated with the UNSPSC Family",
        "type": "String",
        "example": "Computer Equipment and Accessories",
        "notes": "Based on UNSPSC classification"
    },
    "Segment": {
        "description": "UNSPSC Segment number (first 2 digits)",
        "type": "Int32/Int64",
        "example": "43",
        "notes": "Highest level of UNSPSC hierarchy"
    },
    "Segment Title": {
        "description": "Title associated with the UNSPSC Segment",
        "type": "String",
        "example": "Information Technology Broadcasting and Telecommunications",
        "notes": "Based on UNSPSC classification"
    },
    "Location": {
        "description": "Raw location string containing Zip and GPS Coordinates",
        "type": "String",
        "example": "94102\\n(37.7749, -122.4194)",
        "notes": "Format: Zip\\n(Latitude, Longitude)"
    },
    "Location Zip": {
        "description": "Extracted Zip Code from Location field",
        "type": "String",
        "example": "94102",
        "notes": "Derived field via regex extraction"
    },
    "Latitude": {
        "description": "Extracted Latitude from Location field",
        "type": "Double",
        "example": "37.7749",
        "notes": "GPS coordinate, derived field"
    },
    "Longitude": {
        "description": "Extracted Longitude from Location field",
        "type": "Double",
        "example": "-122.4194",
        "notes": "GPS coordinate, derived field"
    }
}


class FieldLookupInput(BaseModel):
    """Input schema for the field lookup tool."""
    field_names: List[str] = Field(
        description="List of field names to look up in the data dictionary"
    )


@tool("lookup_field_definitions", args_schema=FieldLookupInput)
def lookup_field_definitions(field_names: List[str]) -> str:
    """
    Look up field definitions, data types, and examples from the data dictionary.
    Use this tool BEFORE writing queries to understand field types and correct names.
    
    Args:
        field_names: List of field names to look up
        
    Returns:
        Detailed information about each field including description, type, and examples
    """
    if not field_names:
        return "No field names provided. Please specify field names to look up."
    
    results = []
    for field_name in field_names:
        # Case-insensitive lookup
        matched_field = None
        for key in FIELD_DICTIONARY.keys():
            if key.lower() == field_name.lower():
                matched_field = key
                break
        
        if matched_field:
            field_info = FIELD_DICTIONARY[matched_field]
            result = f"""
Field: {matched_field}
Description: {field_info['description']}
Data Type: {field_info['type']}
Example Values: {field_info['example']}
Notes: {field_info['notes']}
"""
            results.append(result)
        else:
            results.append(f"\nField: {field_name}\nStatus: NOT FOUND in data dictionary\n")
    
    return "\n---".join(results)
