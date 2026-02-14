
from esce.pipeline import Pipeline

def test_hash_length():
    pipeline = Pipeline(["hash"])
    result = pipeline.process(b"abc")
    assert len(result) == 32
