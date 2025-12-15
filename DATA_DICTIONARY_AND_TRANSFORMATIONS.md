# Data Dictionary and ETL Transformations

This document outlines the schema of the Purchase Order Data, describing each field, its original format, and the transformations applied during the ETL (Extract, Transform, Load) process before storage in MongoDB.

## Overview

The dataset contains purchase order information from the State of California. The raw data was in CSV format with mixed types (strings representing numbers, currency symbols, etc.). The ETL pipeline cleanses this data to ensure correct data types for querying and analysis.

## Field Transformations

| Field Name | Description | Original Format | Transformation Applied | Final Type (MongoDB) |
| :--- | :--- | :--- | :--- | :--- |
| **Creation Date** | System Date when the record was created. | String (`MM/DD/YYYY`) | Converted to datetime objects. | `Date` |
| **Purchase Date** | Date of purchase entered by the user. | String (`MM/DD/YYYY`) | Converted to datetime objects. | `Date` |
| **Fiscal Year** | Fiscal year derived from creation date (July 1 - June 30). | String | Whitespace stripped. | `String` |
| **LPA Number** | Leveraged Procurement Agreement (Contract) Number. | String | Whitespace stripped. | `String` |
| **Purchase Order Number** | Unique identifier for the purchase order (per department). | String | Whitespace stripped. | `String` |
| **Requisition Number** | Requisition identifier. | String | Whitespace stripped. | `String` |
| **Acquisition Type** | Broad category of acquisition (e.g., IT Goods, Non-IT Services). | String | Whitespace stripped. | `String` |
| **Sub-Acquisition Type** | Specific sub-category of acquisition. | String | Whitespace stripped. | `String` |
| **Acquisition Method** | Method used to make the purchase. | String | Whitespace stripped. | `String` |
| **Sub-Acquisition Method** | Specific sub-method used. | String | Whitespace stripped. | `String` |
| **Department Name** | Name of the purchasing department. | String | Whitespace stripped. | `String` |
| **Supplier Code** | Unique identifier for the supplier. | Float/String | Converted to numeric, then to nullable Integer. | `Int32` / `Int64` |
| **Supplier Name** | Name of the supplier. | String | Whitespace stripped. | `String` |
| **Supplier Qualifications** | List of certifications (SB, DVBE, etc.). | String (Space/Comma separated) | Split string into a list of strings. | `Array<String>` |
| **Supplier Zip Code** | Zip code of the supplier. | String/Object | Whitespace stripped. | `String` |
| **CalCard** | Indicates if a State credit card was used. | String (`YES`/`NO`) | Mapped to Boolean values. | `Boolean` |
| **Item Name** | Name of the item purchased. | String | Whitespace stripped. | `String` |
| **Item Description** | Detailed description of the item. | String | Whitespace stripped. | `String` |
| **Quantity** | Quantity of items purchased. | Float/String | Converted to numeric (floats preserved). | `Double` |
| **Unit Price** | Price per individual unit. | String (`$1,234.56`) | Removed `$`, `,`, `()`. Converted to float. | `Double` |
| **Total Price** | Total cost (Quantity * Unit Price). | String (`$1,234.56`) | Removed `$`, `,`, `()`. Converted to float. | `Double` |
| **Classification Codes** | Raw UNSPSC codes (may contain multiple). | String | Split string into a list of strings. | `Array<String>` |
| **Normalized UNSPSC** | Primary 8-digit UNSPSC code. | Float/String | Converted to numeric, then to nullable Integer. | `Int32` / `Int64` |
| **Commodity Title** | Title associated with the UNSPSC code. | String | Whitespace stripped. | `String` |
| **Class** | UNSPSC Class number. | Float/String | Converted to numeric, then to nullable Integer. | `Int32` / `Int64` |
| **Class Title** | Title associated with the Class. | String | Whitespace stripped. | `String` |
| **Family** | UNSPSC Family number. | Float/String | Converted to numeric, then to nullable Integer. | `Int32` / `Int64` |
| **Family Title** | Title associated with the Family. | String | Whitespace stripped. | `String` |
| **Segment** | UNSPSC Segment number. | Float/String | Converted to numeric, then to nullable Integer. | `Int32` / `Int64` |
| **Segment Title** | Title associated with the Segment. | String | Whitespace stripped. | `String` |
| **Location** | Raw location string containing Zip and Coordinates. | String (`Zip\n(Lat, Lon)`) | Parsed to extract components (original kept). | `String` |
| **Location Zip** | Extracted Zip Code from Location. | N/A (Derived) | Extracted via Regex. | `String` |
| **Latitude** | Extracted Latitude from Location. | N/A (Derived) | Extracted via Regex. | `Double` |
| **Longitude** | Extracted Longitude from Location. | N/A (Derived) | Extracted via Regex. | `Double` |

## General Handling
- **Missing Values (NaN/Null):** All Pandas `NaN` or `NaT` values were converted to Python `None` before insertion, which results in `null` fields in MongoDB.
- **Whitespace:** Leading and trailing whitespace was removed from all text fields.
