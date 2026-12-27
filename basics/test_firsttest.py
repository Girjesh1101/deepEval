from deepeval.test_case import LLMTestCase
from deepeval import evaluate
from deepeval.metrics import ExactMatchMetric

test_case = LLMTestCase(
    input='what is the capital of france?',
    expected_output='The capital of franch is paris.',
    actual_output='The capital of franch is paris.'
)

evaluate([test_case], metrics= [
    ExactMatchMetric()
])