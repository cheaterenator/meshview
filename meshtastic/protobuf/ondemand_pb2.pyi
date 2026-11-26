from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class OnDemandType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNKNOWN_TYPE: _ClassVar[OnDemandType]
    REQUEST_PACKET_RX_HISTORY: _ClassVar[OnDemandType]
    RESPONSE_PACKET_RX_HISTORY: _ClassVar[OnDemandType]
    REQUEST_NODES_ONLINE: _ClassVar[OnDemandType]
    RESPONSE_NODES_ONLINE: _ClassVar[OnDemandType]
    REQUEST_PING: _ClassVar[OnDemandType]
    RESPONSE_PING: _ClassVar[OnDemandType]
    REQUEST_RX_AVG_TIME: _ClassVar[OnDemandType]
    RESPONSE_RX_AVG_TIME: _ClassVar[OnDemandType]
    REQUEST_PORT_COUNTER_HISTORY: _ClassVar[OnDemandType]
    RESPONSE_PORT_COUNTER_HISTORY: _ClassVar[OnDemandType]
    REQUEST_PACKET_EXCHANGE_HISTORY: _ClassVar[OnDemandType]
    RESPONSE_PACKET_EXCHANGE_HISTORY: _ClassVar[OnDemandType]
    REQUEST_AIR_ACTIVITY_HISTORY: _ClassVar[OnDemandType]
    RESPONSE_AIR_ACTIVITY_HISTORY: _ClassVar[OnDemandType]
    REQUEST_NODE_STATS: _ClassVar[OnDemandType]
    RESPONSE_NODE_STATS: _ClassVar[OnDemandType]
    REQUEST_FW_PLUS_VERSION: _ClassVar[OnDemandType]
    RESPONSE_FW_PLUS_VERSION: _ClassVar[OnDemandType]
    REQUEST_ROUTING_ERRORS: _ClassVar[OnDemandType]
    RESPONSE_ROUTING_ERRORS: _ClassVar[OnDemandType]
    REQUEST_PING_ACK: _ClassVar[OnDemandType]
    RESPONSE_PING_ACK: _ClassVar[OnDemandType]
    REQUEST_SNIFFER_ENABLE: _ClassVar[OnDemandType]
    REQUEST_SNIFFER_DISABLE: _ClassVar[OnDemandType]
    REQUEST_SNIFFER_STATE: _ClassVar[OnDemandType]
    RESPONSE_SNIFFER_STATE: _ClassVar[OnDemandType]
    REQUEST_NODE_STATS_BROADCAST_CONFIG: _ClassVar[OnDemandType]
    RESPONSE_NODE_STATS_BROADCAST_CONFIG: _ClassVar[OnDemandType]
    REQUEST_SET_NODE_STATS_BROADCAST_CONFIG: _ClassVar[OnDemandType]
    REQUEST_LOCAL_STATS_BROADCAST_CONFIG: _ClassVar[OnDemandType]
    RESPONSE_LOCAL_STATS_BROADCAST_CONFIG: _ClassVar[OnDemandType]
    REQUEST_SET_LOCAL_STATS_BROADCAST_CONFIG: _ClassVar[OnDemandType]
UNKNOWN_TYPE: OnDemandType
REQUEST_PACKET_RX_HISTORY: OnDemandType
RESPONSE_PACKET_RX_HISTORY: OnDemandType
REQUEST_NODES_ONLINE: OnDemandType
RESPONSE_NODES_ONLINE: OnDemandType
REQUEST_PING: OnDemandType
RESPONSE_PING: OnDemandType
REQUEST_RX_AVG_TIME: OnDemandType
RESPONSE_RX_AVG_TIME: OnDemandType
REQUEST_PORT_COUNTER_HISTORY: OnDemandType
RESPONSE_PORT_COUNTER_HISTORY: OnDemandType
REQUEST_PACKET_EXCHANGE_HISTORY: OnDemandType
RESPONSE_PACKET_EXCHANGE_HISTORY: OnDemandType
REQUEST_AIR_ACTIVITY_HISTORY: OnDemandType
RESPONSE_AIR_ACTIVITY_HISTORY: OnDemandType
REQUEST_NODE_STATS: OnDemandType
RESPONSE_NODE_STATS: OnDemandType
REQUEST_FW_PLUS_VERSION: OnDemandType
RESPONSE_FW_PLUS_VERSION: OnDemandType
REQUEST_ROUTING_ERRORS: OnDemandType
RESPONSE_ROUTING_ERRORS: OnDemandType
REQUEST_PING_ACK: OnDemandType
RESPONSE_PING_ACK: OnDemandType
REQUEST_SNIFFER_ENABLE: OnDemandType
REQUEST_SNIFFER_DISABLE: OnDemandType
REQUEST_SNIFFER_STATE: OnDemandType
RESPONSE_SNIFFER_STATE: OnDemandType
REQUEST_NODE_STATS_BROADCAST_CONFIG: OnDemandType
RESPONSE_NODE_STATS_BROADCAST_CONFIG: OnDemandType
REQUEST_SET_NODE_STATS_BROADCAST_CONFIG: OnDemandType
REQUEST_LOCAL_STATS_BROADCAST_CONFIG: OnDemandType
RESPONSE_LOCAL_STATS_BROADCAST_CONFIG: OnDemandType
REQUEST_SET_LOCAL_STATS_BROADCAST_CONFIG: OnDemandType

class FwPlusVersion(_message.Message):
    __slots__ = ("version_number",)
    VERSION_NUMBER_FIELD_NUMBER: _ClassVar[int]
    version_number: int
    def __init__(self, version_number: _Optional[int] = ...) -> None: ...

class NodeStats(_message.Message):
    __slots__ = ("battery_level", "voltage", "channel_utilization", "air_util_tx", "uptime_seconds", "num_packets_tx", "num_packets_rx", "num_packets_rx_bad", "num_online_nodes", "num_total_nodes", "num_rx_dupe", "num_tx_relay", "num_tx_relay_canceled", "reboots", "memory_free_cheap", "memory_total", "cpu_usage_percent", "flash_used_bytes", "flash_total_bytes", "memory_psram_free", "memory_psram_total", "rx_total_bytes", "tx_total_bytes", "ch1_voltage", "ch1_current", "ch2_voltage", "ch2_current", "ch3_voltage", "ch3_current", "flood_counter", "nexthop_counter", "firmware_version", "blocked_by_hoplimit", "fw_plus_version", "wifi_rssi", "wifi_drops", "wifi_drop_reason", "ble_rssi")
    BATTERY_LEVEL_FIELD_NUMBER: _ClassVar[int]
    VOLTAGE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_UTILIZATION_FIELD_NUMBER: _ClassVar[int]
    AIR_UTIL_TX_FIELD_NUMBER: _ClassVar[int]
    UPTIME_SECONDS_FIELD_NUMBER: _ClassVar[int]
    NUM_PACKETS_TX_FIELD_NUMBER: _ClassVar[int]
    NUM_PACKETS_RX_FIELD_NUMBER: _ClassVar[int]
    NUM_PACKETS_RX_BAD_FIELD_NUMBER: _ClassVar[int]
    NUM_ONLINE_NODES_FIELD_NUMBER: _ClassVar[int]
    NUM_TOTAL_NODES_FIELD_NUMBER: _ClassVar[int]
    NUM_RX_DUPE_FIELD_NUMBER: _ClassVar[int]
    NUM_TX_RELAY_FIELD_NUMBER: _ClassVar[int]
    NUM_TX_RELAY_CANCELED_FIELD_NUMBER: _ClassVar[int]
    REBOOTS_FIELD_NUMBER: _ClassVar[int]
    MEMORY_FREE_CHEAP_FIELD_NUMBER: _ClassVar[int]
    MEMORY_TOTAL_FIELD_NUMBER: _ClassVar[int]
    CPU_USAGE_PERCENT_FIELD_NUMBER: _ClassVar[int]
    FLASH_USED_BYTES_FIELD_NUMBER: _ClassVar[int]
    FLASH_TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    MEMORY_PSRAM_FREE_FIELD_NUMBER: _ClassVar[int]
    MEMORY_PSRAM_TOTAL_FIELD_NUMBER: _ClassVar[int]
    RX_TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    TX_TOTAL_BYTES_FIELD_NUMBER: _ClassVar[int]
    CH1_VOLTAGE_FIELD_NUMBER: _ClassVar[int]
    CH1_CURRENT_FIELD_NUMBER: _ClassVar[int]
    CH2_VOLTAGE_FIELD_NUMBER: _ClassVar[int]
    CH2_CURRENT_FIELD_NUMBER: _ClassVar[int]
    CH3_VOLTAGE_FIELD_NUMBER: _ClassVar[int]
    CH3_CURRENT_FIELD_NUMBER: _ClassVar[int]
    FLOOD_COUNTER_FIELD_NUMBER: _ClassVar[int]
    NEXTHOP_COUNTER_FIELD_NUMBER: _ClassVar[int]
    FIRMWARE_VERSION_FIELD_NUMBER: _ClassVar[int]
    BLOCKED_BY_HOPLIMIT_FIELD_NUMBER: _ClassVar[int]
    FW_PLUS_VERSION_FIELD_NUMBER: _ClassVar[int]
    WIFI_RSSI_FIELD_NUMBER: _ClassVar[int]
    WIFI_DROPS_FIELD_NUMBER: _ClassVar[int]
    WIFI_DROP_REASON_FIELD_NUMBER: _ClassVar[int]
    BLE_RSSI_FIELD_NUMBER: _ClassVar[int]
    battery_level: int
    voltage: float
    channel_utilization: float
    air_util_tx: float
    uptime_seconds: int
    num_packets_tx: int
    num_packets_rx: int
    num_packets_rx_bad: int
    num_online_nodes: int
    num_total_nodes: int
    num_rx_dupe: int
    num_tx_relay: int
    num_tx_relay_canceled: int
    reboots: int
    memory_free_cheap: int
    memory_total: int
    cpu_usage_percent: int
    flash_used_bytes: int
    flash_total_bytes: int
    memory_psram_free: int
    memory_psram_total: int
    rx_total_bytes: int
    tx_total_bytes: int
    ch1_voltage: float
    ch1_current: float
    ch2_voltage: float
    ch2_current: float
    ch3_voltage: float
    ch3_current: float
    flood_counter: int
    nexthop_counter: int
    firmware_version: str
    blocked_by_hoplimit: int
    fw_plus_version: int
    wifi_rssi: int
    wifi_drops: int
    wifi_drop_reason: int
    ble_rssi: int
    def __init__(self, battery_level: _Optional[int] = ..., voltage: _Optional[float] = ..., channel_utilization: _Optional[float] = ..., air_util_tx: _Optional[float] = ..., uptime_seconds: _Optional[int] = ..., num_packets_tx: _Optional[int] = ..., num_packets_rx: _Optional[int] = ..., num_packets_rx_bad: _Optional[int] = ..., num_online_nodes: _Optional[int] = ..., num_total_nodes: _Optional[int] = ..., num_rx_dupe: _Optional[int] = ..., num_tx_relay: _Optional[int] = ..., num_tx_relay_canceled: _Optional[int] = ..., reboots: _Optional[int] = ..., memory_free_cheap: _Optional[int] = ..., memory_total: _Optional[int] = ..., cpu_usage_percent: _Optional[int] = ..., flash_used_bytes: _Optional[int] = ..., flash_total_bytes: _Optional[int] = ..., memory_psram_free: _Optional[int] = ..., memory_psram_total: _Optional[int] = ..., rx_total_bytes: _Optional[int] = ..., tx_total_bytes: _Optional[int] = ..., ch1_voltage: _Optional[float] = ..., ch1_current: _Optional[float] = ..., ch2_voltage: _Optional[float] = ..., ch2_current: _Optional[float] = ..., ch3_voltage: _Optional[float] = ..., ch3_current: _Optional[float] = ..., flood_counter: _Optional[int] = ..., nexthop_counter: _Optional[int] = ..., firmware_version: _Optional[str] = ..., blocked_by_hoplimit: _Optional[int] = ..., fw_plus_version: _Optional[int] = ..., wifi_rssi: _Optional[int] = ..., wifi_drops: _Optional[int] = ..., wifi_drop_reason: _Optional[int] = ..., ble_rssi: _Optional[int] = ...) -> None: ...

class RxPacketHistory(_message.Message):
    __slots__ = ("rx_packet_history",)
    RX_PACKET_HISTORY_FIELD_NUMBER: _ClassVar[int]
    rx_packet_history: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, rx_packet_history: _Optional[_Iterable[int]] = ...) -> None: ...

class RxAvgTimeHistory(_message.Message):
    __slots__ = ("rx_avg_history",)
    RX_AVG_HISTORY_FIELD_NUMBER: _ClassVar[int]
    rx_avg_history: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, rx_avg_history: _Optional[_Iterable[int]] = ...) -> None: ...

class PortCounterEntry(_message.Message):
    __slots__ = ("port", "count")
    PORT_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    port: int
    count: int
    def __init__(self, port: _Optional[int] = ..., count: _Optional[int] = ...) -> None: ...

class PortCountersHistory(_message.Message):
    __slots__ = ("port_counter_history",)
    PORT_COUNTER_HISTORY_FIELD_NUMBER: _ClassVar[int]
    port_counter_history: _containers.RepeatedCompositeFieldContainer[PortCounterEntry]
    def __init__(self, port_counter_history: _Optional[_Iterable[_Union[PortCounterEntry, _Mapping]]] = ...) -> None: ...

class RoutingErrorEntry(_message.Message):
    __slots__ = ("num", "counter")
    NUM_FIELD_NUMBER: _ClassVar[int]
    COUNTER_FIELD_NUMBER: _ClassVar[int]
    num: int
    counter: int
    def __init__(self, num: _Optional[int] = ..., counter: _Optional[int] = ...) -> None: ...

class RoutingErrorsHistory(_message.Message):
    __slots__ = ("routing_errors",)
    ROUTING_ERRORS_FIELD_NUMBER: _ClassVar[int]
    routing_errors: _containers.RepeatedCompositeFieldContainer[RoutingErrorEntry]
    def __init__(self, routing_errors: _Optional[_Iterable[_Union[RoutingErrorEntry, _Mapping]]] = ...) -> None: ...

class AirActivityEntry(_message.Message):
    __slots__ = ("tx_time", "rx_time", "rxBad_time")
    TX_TIME_FIELD_NUMBER: _ClassVar[int]
    RX_TIME_FIELD_NUMBER: _ClassVar[int]
    RXBAD_TIME_FIELD_NUMBER: _ClassVar[int]
    tx_time: int
    rx_time: int
    rxBad_time: int
    def __init__(self, tx_time: _Optional[int] = ..., rx_time: _Optional[int] = ..., rxBad_time: _Optional[int] = ...) -> None: ...

class AirActivityHistory(_message.Message):
    __slots__ = ("air_activity_history",)
    AIR_ACTIVITY_HISTORY_FIELD_NUMBER: _ClassVar[int]
    air_activity_history: _containers.RepeatedCompositeFieldContainer[AirActivityEntry]
    def __init__(self, air_activity_history: _Optional[_Iterable[_Union[AirActivityEntry, _Mapping]]] = ...) -> None: ...

class NodeEntry(_message.Message):
    __slots__ = ("node_id", "long_name", "short_name", "last_heard", "snr", "hops")
    NODE_ID_FIELD_NUMBER: _ClassVar[int]
    LONG_NAME_FIELD_NUMBER: _ClassVar[int]
    SHORT_NAME_FIELD_NUMBER: _ClassVar[int]
    LAST_HEARD_FIELD_NUMBER: _ClassVar[int]
    SNR_FIELD_NUMBER: _ClassVar[int]
    HOPS_FIELD_NUMBER: _ClassVar[int]
    node_id: int
    long_name: str
    short_name: str
    last_heard: int
    snr: float
    hops: int
    def __init__(self, node_id: _Optional[int] = ..., long_name: _Optional[str] = ..., short_name: _Optional[str] = ..., last_heard: _Optional[int] = ..., snr: _Optional[float] = ..., hops: _Optional[int] = ...) -> None: ...

class ExchangeEntry(_message.Message):
    __slots__ = ("from_node", "to_node", "port_num")
    FROM_NODE_FIELD_NUMBER: _ClassVar[int]
    TO_NODE_FIELD_NUMBER: _ClassVar[int]
    PORT_NUM_FIELD_NUMBER: _ClassVar[int]
    from_node: int
    to_node: int
    port_num: int
    def __init__(self, from_node: _Optional[int] = ..., to_node: _Optional[int] = ..., port_num: _Optional[int] = ...) -> None: ...

class ExchangeList(_message.Message):
    __slots__ = ("exchange_list",)
    EXCHANGE_LIST_FIELD_NUMBER: _ClassVar[int]
    exchange_list: _containers.RepeatedCompositeFieldContainer[ExchangeEntry]
    def __init__(self, exchange_list: _Optional[_Iterable[_Union[ExchangeEntry, _Mapping]]] = ...) -> None: ...

class NodesList(_message.Message):
    __slots__ = ("node_list",)
    NODE_LIST_FIELD_NUMBER: _ClassVar[int]
    node_list: _containers.RepeatedCompositeFieldContainer[NodeEntry]
    def __init__(self, node_list: _Optional[_Iterable[_Union[NodeEntry, _Mapping]]] = ...) -> None: ...

class Ping(_message.Message):
    __slots__ = ("rx_rssi", "snr", "hop_count")
    RX_RSSI_FIELD_NUMBER: _ClassVar[int]
    SNR_FIELD_NUMBER: _ClassVar[int]
    HOP_COUNT_FIELD_NUMBER: _ClassVar[int]
    rx_rssi: int
    snr: float
    hop_count: int
    def __init__(self, rx_rssi: _Optional[int] = ..., snr: _Optional[float] = ..., hop_count: _Optional[int] = ...) -> None: ...

class NodeStatsBroadcastConfig(_message.Message):
    __slots__ = ("enabled", "interval_secs")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    INTERVAL_SECS_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    interval_secs: int
    def __init__(self, enabled: bool = ..., interval_secs: _Optional[int] = ...) -> None: ...

class LocalStatsBroadcastConfig(_message.Message):
    __slots__ = ("local_stats_enabled", "local_stats_interval_secs", "local_stats_extended_enabled", "local_stats_extended_interval_secs")
    LOCAL_STATS_ENABLED_FIELD_NUMBER: _ClassVar[int]
    LOCAL_STATS_INTERVAL_SECS_FIELD_NUMBER: _ClassVar[int]
    LOCAL_STATS_EXTENDED_ENABLED_FIELD_NUMBER: _ClassVar[int]
    LOCAL_STATS_EXTENDED_INTERVAL_SECS_FIELD_NUMBER: _ClassVar[int]
    local_stats_enabled: bool
    local_stats_interval_secs: int
    local_stats_extended_enabled: bool
    local_stats_extended_interval_secs: int
    def __init__(self, local_stats_enabled: bool = ..., local_stats_interval_secs: _Optional[int] = ..., local_stats_extended_enabled: bool = ..., local_stats_extended_interval_secs: _Optional[int] = ...) -> None: ...

class OnDemandRequest(_message.Message):
    __slots__ = ("request_type", "node_stats_broadcast_config", "local_stats_broadcast_config")
    REQUEST_TYPE_FIELD_NUMBER: _ClassVar[int]
    NODE_STATS_BROADCAST_CONFIG_FIELD_NUMBER: _ClassVar[int]
    LOCAL_STATS_BROADCAST_CONFIG_FIELD_NUMBER: _ClassVar[int]
    request_type: OnDemandType
    node_stats_broadcast_config: NodeStatsBroadcastConfig
    local_stats_broadcast_config: LocalStatsBroadcastConfig
    def __init__(self, request_type: _Optional[_Union[OnDemandType, str]] = ..., node_stats_broadcast_config: _Optional[_Union[NodeStatsBroadcastConfig, _Mapping]] = ..., local_stats_broadcast_config: _Optional[_Union[LocalStatsBroadcastConfig, _Mapping]] = ...) -> None: ...

class SnifferState(_message.Message):
    __slots__ = ("enabled",)
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    def __init__(self, enabled: bool = ...) -> None: ...

class OnDemandResponse(_message.Message):
    __slots__ = ("response_type", "rx_packet_history", "node_list", "ping", "rx_avg_time_history", "port_counter_history", "exchange_packet_log", "air_activity_history", "node_stats", "fw_plus_version", "routing_errors", "sniffer_state", "node_stats_broadcast_config", "local_stats_broadcast_config")
    RESPONSE_TYPE_FIELD_NUMBER: _ClassVar[int]
    RX_PACKET_HISTORY_FIELD_NUMBER: _ClassVar[int]
    NODE_LIST_FIELD_NUMBER: _ClassVar[int]
    PING_FIELD_NUMBER: _ClassVar[int]
    RX_AVG_TIME_HISTORY_FIELD_NUMBER: _ClassVar[int]
    PORT_COUNTER_HISTORY_FIELD_NUMBER: _ClassVar[int]
    EXCHANGE_PACKET_LOG_FIELD_NUMBER: _ClassVar[int]
    AIR_ACTIVITY_HISTORY_FIELD_NUMBER: _ClassVar[int]
    NODE_STATS_FIELD_NUMBER: _ClassVar[int]
    FW_PLUS_VERSION_FIELD_NUMBER: _ClassVar[int]
    ROUTING_ERRORS_FIELD_NUMBER: _ClassVar[int]
    SNIFFER_STATE_FIELD_NUMBER: _ClassVar[int]
    NODE_STATS_BROADCAST_CONFIG_FIELD_NUMBER: _ClassVar[int]
    LOCAL_STATS_BROADCAST_CONFIG_FIELD_NUMBER: _ClassVar[int]
    response_type: OnDemandType
    rx_packet_history: RxPacketHistory
    node_list: NodesList
    ping: Ping
    rx_avg_time_history: RxAvgTimeHistory
    port_counter_history: PortCountersHistory
    exchange_packet_log: ExchangeList
    air_activity_history: AirActivityHistory
    node_stats: NodeStats
    fw_plus_version: FwPlusVersion
    routing_errors: RoutingErrorsHistory
    sniffer_state: SnifferState
    node_stats_broadcast_config: NodeStatsBroadcastConfig
    local_stats_broadcast_config: LocalStatsBroadcastConfig
    def __init__(self, response_type: _Optional[_Union[OnDemandType, str]] = ..., rx_packet_history: _Optional[_Union[RxPacketHistory, _Mapping]] = ..., node_list: _Optional[_Union[NodesList, _Mapping]] = ..., ping: _Optional[_Union[Ping, _Mapping]] = ..., rx_avg_time_history: _Optional[_Union[RxAvgTimeHistory, _Mapping]] = ..., port_counter_history: _Optional[_Union[PortCountersHistory, _Mapping]] = ..., exchange_packet_log: _Optional[_Union[ExchangeList, _Mapping]] = ..., air_activity_history: _Optional[_Union[AirActivityHistory, _Mapping]] = ..., node_stats: _Optional[_Union[NodeStats, _Mapping]] = ..., fw_plus_version: _Optional[_Union[FwPlusVersion, _Mapping]] = ..., routing_errors: _Optional[_Union[RoutingErrorsHistory, _Mapping]] = ..., sniffer_state: _Optional[_Union[SnifferState, _Mapping]] = ..., node_stats_broadcast_config: _Optional[_Union[NodeStatsBroadcastConfig, _Mapping]] = ..., local_stats_broadcast_config: _Optional[_Union[LocalStatsBroadcastConfig, _Mapping]] = ...) -> None: ...

class OnDemand(_message.Message):
    __slots__ = ("packet_index", "packet_total", "request", "response")
    PACKET_INDEX_FIELD_NUMBER: _ClassVar[int]
    PACKET_TOTAL_FIELD_NUMBER: _ClassVar[int]
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    packet_index: int
    packet_total: int
    request: OnDemandRequest
    response: OnDemandResponse
    def __init__(self, packet_index: _Optional[int] = ..., packet_total: _Optional[int] = ..., request: _Optional[_Union[OnDemandRequest, _Mapping]] = ..., response: _Optional[_Union[OnDemandResponse, _Mapping]] = ...) -> None: ...
