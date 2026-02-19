import xml.etree.ElementTree as ET
import pandas as pd
from typing import List, Dict, Optional
from ..core.logger import logger

class XmlParser:
    @staticmethod
    def parse_folio_details(xml_path: str) -> pd.DataFrame:
        """
        Parses the D110 (Folio Details) XML report.
        Extracts bill info and transaction details.
        """
        try:
            tree = ET.parse(xml_path)
            root = tree.getroot()
            
            # Verify root tag
            if 'FOLIO_DETAILS' not in root.tag:
                logger.warning(f"File {xml_path} does not appear to be a FOLIO_DETAILS report.")
                return pd.DataFrame()

            data = []
            
            # Navigate schema: LIST_G_BILL_NO -> G_BILL_NO -> LIST_G_TRX_NO -> G_TRX_NO
            for bill in root.findall('.//G_BILL_NO'):
                bill_info = {
                    'BillNo': (bill.findtext('BILL_NO') or '').strip(),
                    'FiscalBillNo': (bill.findtext('FISCAL_BILL_NO') or '').strip(),
                    'Room': (bill.findtext('ROOM') or '').strip(),
                    'GuestName': (bill.findtext('DISPLAY_NAME') or '').strip(),
                    'BillGenDate': (bill.findtext('BILL_GENERATION_DATE_CHAR') or '').strip()
                }
                
                # Transactions
                for trx in bill.findall('.//G_TRX_NO'):
                    row = bill_info.copy()
                    row.update({
                        'TrxDate': (trx.findtext('TRX_DATE') or '').strip(),
                        'FtDebit': (trx.findtext('FT_DEBIT') or '').strip(),
                        'FtCredit': (trx.findtext('FT_CREDIT') or '').strip(),
                        'TransactionDescription': (trx.findtext('TRANSACTION_DESCRIPTION') or '').strip(),
                        'TrxNo': (trx.findtext('TRX_NO') or '').strip()
                    })
                    data.append(row)
            
            df = pd.DataFrame(data)
            logger.info(f"Parsed D110 XML: {len(df)} records found.")
            return df
            
        except ET.ParseError as e:
            logger.error(f"XML Parse Error in {xml_path}: {e}")
            return pd.DataFrame()
        except Exception as e:
            logger.error(f"Error parsing D110 {xml_path}: {e}")
            return pd.DataFrame()

    @staticmethod
    def parse_departure_all(xml_path: str) -> pd.DataFrame:
        """
        Parses the P112 (Departure All) XML report.
        Extracts room and guest departure info.
        """
        try:
            tree = ET.parse(xml_path)
            root = tree.getroot()
            
            if 'DEPARTURE_ALL' not in root.tag:
                logger.warning(f"File {xml_path} does not appear to be a DEPARTURE_ALL report.")
                return pd.DataFrame()

            refined_data = []
            # Schema: LIST_G_DEPARTURE -> G_DEPARTURE -> LIST_G_ROOM -> G_ROOM
            # Use refined iteration to capture parent date
            for dep_group in root.findall('.//G_DEPARTURE'):
                dep_date = (dep_group.findtext('DEPARTURE') or '').strip()
                for room in dep_group.findall('.//G_ROOM'):
                     row = {
                        'Room': (room.findtext('ROOM') or '').strip(),
                        'GuestName': (room.findtext('GUEST_NAME') or '').strip(),
                        'Arrival': (room.findtext('ARRIVAL') or '').strip(),
                        'Departure': dep_date, # From parent
                        'ResvStatus': (room.findtext('RESV_STATUS') or '').strip(),
                        'Adults': (room.findtext('ADULTS') or '').strip(),
                        'Children': (room.findtext('CHILDREN') or '').strip()
                    }
                     refined_data.append(row)

            df = pd.DataFrame(refined_data)
            logger.info(f"Parsed P112 XML: {len(df)} records found.")
            return df
            
        except Exception as e:
            logger.error(f"Error parsing P112 {xml_path}: {e}")
            return pd.DataFrame()
