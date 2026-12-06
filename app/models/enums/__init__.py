from enum import Enum


class EvidenceLevel(str, Enum):
    VERIFIED_PRIMARY = "verified_primary"
    VERIFIED_SECONDARY = "verified_secondary"
    ATTRIBUTED = "attributed"
    PROBABLE = "probable"
    PENDING = "pending"
    CONTRADICTED = "contradicted"
    DO_NOT_USE = "do_not_use"

class EntityType(str, Enum):
    VENUE = "venue"
    EVENT = "event"
    ARTIST = "artist"
    ORCHESTRA = "orchestra"
    RADIO = "radio"
    TIMELINE = "timeline"
    OTHER = "other"
