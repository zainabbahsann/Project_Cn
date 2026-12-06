
import ipaddress


def get_network_identity(request):
    """
    Identify the client's IP address and browser information.
    """

    client_ip = None

    if request.client:
        client_ip = request.client.host

    user_agent = request.headers.get("user-agent", "Unknown")

    if client_ip:
        try:
            ip = ipaddress.ip_address(client_ip)

            if ip.is_loopback:
                network_type = "localhost"
            elif ip.is_private:
                network_type = "private"
            else:
                network_type = "public"

        except ValueError:
            network_type = "unknown"
    else:
        network_type = "unknown"

    return {
        "ip_address": client_ip,
        "user_agent": user_agent,
        "network_type": network_type,
    }
