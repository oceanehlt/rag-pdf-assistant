from src import rag_pdf

def test_no_docs():
    assert rag_pdf.answer('foo', []) == 'No evidence found for the query.'

