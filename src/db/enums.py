from enum import StrEnum


class VideoStatus(StrEnum):
    new = "new"
    transcoded = "transcoded"
    recognized = "recognized"
