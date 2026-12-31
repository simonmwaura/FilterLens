from app.services.anonymizer import anonymize

def test_anonymize():
    assert anonymize("@juma 0712345678") == "@user <phone>"
