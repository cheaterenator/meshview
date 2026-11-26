"""MT_SW device statistics: Telemetry extensions, OnDemand decoding and answer assembly."""

from types import SimpleNamespace

from meshtastic.protobuf import ondemand_pb2 as od
from meshtastic.protobuf.mtsw_telemetry_pb2 import TelemetryExtension
from meshtastic.protobuf.portnums_pb2 import PortNum
from meshtastic.protobuf.telemetry_pb2 import Telemetry
from meshview import decode_payload


def test_local_stats_extended_decodes_with_the_extension():
    extension = TelemetryExtension(time=1_700_000_000)
    extension.local_stats_extended.cpu_usage_percent = 12
    payload = decode_payload.decode_payload(PortNum.TELEMETRY_APP, extension.SerializeToString())
    assert payload.WhichOneof("variant") == "local_stats_extended"
    assert payload.local_stats_extended.cpu_usage_percent == 12


def test_upstream_telemetry_still_decodes_as_telemetry():
    telemetry = Telemetry(time=1_700_000_000)
    telemetry.local_stats.num_packets_tx = 5
    payload = decode_payload.decode_payload(PortNum.TELEMETRY_APP, telemetry.SerializeToString())
    assert isinstance(payload, Telemetry)
    assert payload.local_stats.num_packets_tx == 5


def test_ondemand_port_decodes():
    message = od.OnDemand()
    message.response.response_type = od.OnDemandType.RESPONSE_PING
    message.response.ping.rx_rssi = -97
    payload = decode_payload.decode_payload(
        decode_payload.ONDEMAND_PORTNUM, message.SerializeToString()
    )
    assert payload.response.ping.rx_rssi == -97


def _part(time_us, index, total, entries):
    message = od.OnDemand(packet_index=index, packet_total=total)
    message.response.response_type = od.OnDemandType.RESPONSE_NODES_ONLINE
    message.response.node_list.node_list.extend(od.NodeEntry(node_id=n) for n in entries)
    packet = SimpleNamespace(import_time_us=time_us, to_node_id=42)
    return packet, message


def test_multi_packet_answer_is_merged_without_stale_parts():
    from meshview.web_api import api

    minute = 60 * 1_000_000
    parts = [  # newest first, as the endpoint collects them
        _part(100 * minute, 1, 2, [3]),
        _part(99 * minute, 0, 2, [1, 2]),
        _part(10 * minute, 0, 1, [99]),  # an older, complete answer
    ]
    answer = api._ondemand_answer(parts)
    assert answer["response_type"] == "RESPONSE_NODES_ONLINE"
    assert answer["packet_total"] == 2
    assert answer["packets_received"] == 2
    assert [e["node_id"] for e in answer["data"]["node_list"]] == [1, 2, 3]


def test_routing_error_entries_get_names_and_zero_readings_are_kept():
    from meshview.web_api import api

    message = od.OnDemand()
    message.response.response_type = od.OnDemandType.RESPONSE_ROUTING_ERRORS
    message.response.routing_errors.routing_errors.add(num=3, counter=0)
    answer = api._ondemand_answer([(SimpleNamespace(import_time_us=1, to_node_id=1), message)])
    assert answer["data"]["routing_errors"] == [{"num": 3, "counter": 0, "name": "TIMEOUT"}]
