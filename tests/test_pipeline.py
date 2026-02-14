
from esce.pipeline import Pipeline

def test_xor_pipeline():
    pipeline = Pipeline(["xor"])
    data = b"hello"
    result = pipeline.process(data)
    assert result != data
