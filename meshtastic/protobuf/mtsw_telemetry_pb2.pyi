from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LocalStatsExtended(_message.Message):
    __slots__ = ("memory_free_cheap", "memory_total", "cpu_usage_percent", "flash_used_bytes", "flash_total_bytes", "memory_psram_free", "memory_psram_total", "wifi_rssi", "wifi_drops", "wifi_drop_reason", "ble_rssi")
    MEMORY_FREE_CHEAP_FIELD_NUMBER: _ClassVar[int]
    MEMORY_TOTAL_FIELD_NUMBER: _ClassVar[int]
    CPU_USAGE_PERCENT_FIELD_NUMBER: _ClassVar[int]
    FLASH_USED_BYTES_FIELD_NUMBER: _ClassVar[int]
    FLASH_TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    MEMORY_PSRAM_FREE_FIELD_NUMBER: _ClassVar[int]
    MEMORY_PSRAM_TOTAL_FIELD_NUMBER: _ClassVar[int]
    WIFI_RSSI_FIELD_NUMBER: _ClassVar[int]
    WIFI_DROPS_FIELD_NUMBER: _ClassVar[int]
    WIFI_DROP_REASON_FIELD_NUMBER: _ClassVar[int]
    BLE_RSSI_FIELD_NUMBER: _ClassVar[int]
    memory_free_cheap: int
    memory_total: int
    cpu_usage_percent: int
    flash_used_bytes: int
    flash_total_bytes: int
    memory_psram_free: int
    memory_psram_total: int
    wifi_rssi: int
    wifi_drops: int
    wifi_drop_reason: int
    ble_rssi: int
    def __init__(self, memory_free_cheap: _Optional[int] = ..., memory_total: _Optional[int] = ..., cpu_usage_percent: _Optional[int] = ..., flash_used_bytes: _Optional[int] = ..., flash_total_bytes: _Optional[int] = ..., memory_psram_free: _Optional[int] = ..., memory_psram_total: _Optional[int] = ..., wifi_rssi: _Optional[int] = ..., wifi_drops: _Optional[int] = ..., wifi_drop_reason: _Optional[int] = ..., ble_rssi: _Optional[int] = ...) -> None: ...

class TelemetryExtension(_message.Message):
    __slots__ = ("time", "local_stats_extended")
    TIME_FIELD_NUMBER: _ClassVar[int]
    LOCAL_STATS_EXTENDED_FIELD_NUMBER: _ClassVar[int]
    time: int
    local_stats_extended: LocalStatsExtended
    def __init__(self, time: _Optional[int] = ..., local_stats_extended: _Optional[_Union[LocalStatsExtended, _Mapping]] = ...) -> None: ...
