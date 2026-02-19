import os
import pytest
from src.comversa_automation.services.xml_parser import XmlParser
from src.comversa_automation.config.settings import INPUT_DIR

def test_parse_d110():
    # Find d110 file
    files = [f for f in os.listdir(INPUT_DIR) if 'folio_details' in f.lower() and f.endswith('.xml')]
    if not files:
        pytest.skip("No D110 XML file found in input")
        
    xml_path = os.path.join(INPUT_DIR, files[0])
    df = XmlParser.parse_folio_details(xml_path)
    
    assert not df.empty
    assert 'BillNo' in df.columns
    assert 'TransactionDescription' in df.columns
    print(f"\nD110 Head:\n{df.head()}")

def test_parse_p112():
    # Find p112 file
    files = [f for f in os.listdir(INPUT_DIR) if 'departure_all' in f.lower() and f.endswith('.xml')]
    if not files:
        pytest.skip("No P112 XML file found in input")
        
    xml_path = os.path.join(INPUT_DIR, files[0])
    df = XmlParser.parse_departure_all(xml_path)
    
    assert not df.empty
    assert 'Room' in df.columns
    assert 'GuestName' in df.columns
    print(f"\nP112 Head:\n{df.head()}")
