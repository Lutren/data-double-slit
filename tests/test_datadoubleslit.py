import numpy as np

from datadoubleslit import DataDoubleSlit


def test_string_patterns_are_stable_across_instances():
    tool_a = DataDoubleSlit(screen_size=128)
    tool_b = DataDoubleSlit(screen_size=128)

    result_a = tool_a.run("functional matrix")
    result_b = tool_b.run("functional matrix")

    assert np.allclose(result_a.pattern, result_b.pattern)


def test_interference_score_is_normalized():
    tool = DataDoubleSlit(screen_size=128)
    result = tool.run("observacionismo")

    assert 0.0 <= result.interference_score <= 1.0


def test_observe_handles_zero_intensity_without_crashing():
    tool = DataDoubleSlit(screen_size=64)
    result = tool.run(np.zeros(64), observe=True)

    assert result.collapse_positions is not None
    assert len(result.collapse_positions) == 1000
