from __future__ import annotations

from blender_mcp.bbox import bbox_clearance, bbox_from_corners, bbox_intersects, bbox_minimum_translation


def test_bbox_helpers_detect_overlap_and_translation() -> None:
    a = {"min": [0.0, 0.0, 0.0], "max": [1.0, 1.0, 1.0], "center": [0.5, 0.5, 0.5]}
    b = {"min": [0.5, 0.25, 0.25], "max": [1.5, 0.75, 0.75], "center": [1.0, 0.5, 0.5]}

    assert bbox_intersects(a, b) is True
    assert bbox_minimum_translation(a, b)[0] != 0.0


def test_bbox_clearance_reports_separation() -> None:
    a = {"min": [0.0, 0.0, 0.0], "max": [1.0, 1.0, 1.0], "center": [0.5, 0.5, 0.5]}
    b = {"min": [2.0, 0.0, 0.0], "max": [3.0, 1.0, 1.0], "center": [2.5, 0.5, 0.5]}

    assert bbox_intersects(a, b) is False
    assert bbox_clearance(a, b)[0] == 1.0


def test_translation_uses_distance_to_exit_a_containing_interval() -> None:
    a = bbox_from_corners([(0, 0, 0), (10, 10, 10)])
    b = bbox_from_corners([(4, 8, 2), (5, 11, 8)])
    assert bbox_minimum_translation(a, b) == [0.0, 2.0, 0.0]
    assert bbox_minimum_translation(b, a) == [0.0, -2.0, 0.0]


def test_translation_for_nested_and_separated_boxes() -> None:
    outer = bbox_from_corners([(0, 0, 0), (10, 10, 10)])
    inner = bbox_from_corners([(7, 4, 4), (9, 6, 6)])
    assert bbox_minimum_translation(outer, inner) == [3.0, 0.0, 0.0]
    for x in (10, 11):
        other = bbox_from_corners([(x, 4, 4), (x + 2, 6, 6)])
        assert bbox_minimum_translation(outer, other) == [0.0, 0.0, 0.0]
