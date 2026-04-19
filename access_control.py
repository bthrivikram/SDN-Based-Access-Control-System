from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

# Store allowed hosts (whitelist)
learned_hosts = []

def _handle_ConnectionUp(event):
    log.info("Switch %s has connected", event.dpid)


def _handle_PacketIn(event):
    packet = event.parsed

    # Ignore incomplete packets
    if not packet.parsed:
        return

    src = packet.src
    dst = packet.dst

    # ✅ STEP 1: Always allow broadcast/multicast (ARP, etc.)
    if dst.is_multicast:
        msg = of.ofp_packet_out()
        msg.data = event.ofp
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        event.connection.send(msg)
        return

    # ✅ STEP 2: Learn first two hosts (whitelist)
    if src not in learned_hosts and len(learned_hosts) < 2:
        learned_hosts.append(src)
        log.info("Added to whitelist: %s", src)

    # ✅ STEP 3: Allow traffic only from whitelisted hosts
    if src in learned_hosts:
        log.info("ALLOW: %s -> %s", src, dst)

        msg = of.ofp_flow_mod()
        msg.match = of.ofp_match.from_packet(packet)
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))

        event.connection.send(msg)

    else:
        log.info("BLOCK: %s -> %s", src, dst)

        msg = of.ofp_flow_mod()
        msg.match = of.ofp_match.from_packet(packet)
        # No action = DROP

        event.connection.send(msg)


def launch():
    log.info("Starting SDN Access Control Controller")

    core.openflow.addListenerByName("ConnectionUp", _handle_ConnectionUp)
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)