from litemigrate.view_circular_dependency_detector import ViewCircularDependencyDetector


def test_view_cycles():
    no_cycle = {"v1": ["t1"], "v2": ["v1"]}
    assert ViewCircularDependencyDetector.detect_cycles(no_cycle) is False
    with_cycle = {"v1": ["v2"], "v2": ["v1"]}
    assert ViewCircularDependencyDetector.detect_cycles(with_cycle) is True
