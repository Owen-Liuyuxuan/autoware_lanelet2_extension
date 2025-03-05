import autoware_lanelet2_extension_python._lanelet2_extension_python_boost_python_utility as _utility_cpp
import lanelet2
import numpy as np

combineLaneletsShape = _utility_cpp.combineLaneletsShape
generateFineCenterline = _utility_cpp.generateFineCenterline
getCenterlineWithOffset = _utility_cpp.getCenterlineWithOffset
getRightBoundWithOffset = _utility_cpp.getRightBoundWithOffset
getLeftBoundWithOffset = _utility_cpp.getLeftBoundWithOffset
getExpandedLanelet = _utility_cpp.getExpandedLanelet
getExpandedLanelets = _utility_cpp.getExpandedLanelets
overwriteLaneletsCenterline = _utility_cpp.overwriteLaneletsCenterline
getConflictingLanelets = _utility_cpp.getConflictingLanelets
lineStringWithWidthToPolygon = _utility_cpp.lineStringWithWidthToPolygon
lineStringToPolygon = _utility_cpp.lineStringToPolygon


def getLaneletLength2d(*args):
    if len(args) == 1 and isinstance(args[0], lanelet2.core.Lanelet):
        return _utility_cpp.getLaneletLength2d(args[0])
    if len(args) == 1 and isinstance(args[0], list):
        return _utility_cpp.getLaneletLength2d(args[0])
    raise TypeError(
        "argument number does not match or 1st argument is not Lanelet or [Lanelet] type"
    )


def getLaneletLength3d(*args):
    if len(args) == 1 and isinstance(args[0], lanelet2.core.Lanelet):
        return _utility_cpp.getLaneletLength3d(args[0])
    if len(args) == 1 and isinstance(args[0], list):
        return _utility_cpp.getLaneletLength3d(args[0])
    raise TypeError(
        "argument number does not match or 1st argument is not Lanelet or [Lanelet] type"
    )


def getArcCoordinates(lanelet_sequence, pose: np.ndarray):
    """
    Args:
        lanelet_sequence: Sequence of lanelets
        pose: numpy array [x, y, z, yaw] representing position and orientation
    """
    return _utility_cpp.getArcCoordinates(lanelet_sequence, np.array(pose, dtype=np.double).tobytes())


getClosestSegment = _utility_cpp.getClosestSegment
getPolygonFromArcLength = _utility_cpp.getPolygonFromArcLength


def getLaneletAngle(lanelet, point: np.ndarray):
    """
    Args:
        lanelet: Lanelet object
        point: numpy array [x, y, z] representing 3D point
    """
    return _utility_cpp.getLaneletAngle(lanelet, np.array(point, dtype=np.double).tobytes())


def isInLanelet(pose, lanelet, radius=0.0):
    """
    Args:
        pose: numpy array [x, y, z, yaw] representing position and orientation
        lanelet: Lanelet object
        radius: float
    """
    return _utility_cpp.isInLanelet(np.array(pose, dtype=np.double).tobytes(), lanelet, radius)


def getClosestCenterPose(lanelet, point: np.ndarray):
    """
    Args:
        lanelet: Lanelet object
        point: numpy array [x, y, z] representing 3D point
    Returns:
        numpy array [x, y, z, yaw] representing position and orientation
    """
    pose_array = _utility_cpp.getClosestCenterPose(lanelet, np.array(point, dtype=np.double).tobytes())
    return np.array(pose_array)  # Returns [x, y, z, yaw]


def getLateralDistanceToCenterline(lanelet, pose):
    """
    Args:
        lanelet: Lanelet object
        pose: numpy array [x, y, z, yaw] representing position and orientation
    """
    return _utility_cpp.getLateralDistanceToCenterline(lanelet, np.array(pose, dtype=np.double).tobytes())


def getLateralDistanceToClosestLanelet(lanelet_sequence, pose):
    """
    Args:
        lanelet_sequence: Sequence of lanelets
        pose: numpy array [x, y, z, yaw] representing position and orientation
    """
    return _utility_cpp.getLateralDistanceToClosestLanelet(lanelet_sequence, np.array(pose, dtype=np.double).tobytes())
