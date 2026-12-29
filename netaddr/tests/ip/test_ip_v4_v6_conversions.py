from netaddr import IPAddress, IPNetwork


def test_ip_v4_to_ipv6_mapped():
    ip = IPAddress('192.0.2.15').ipv6()
    assert ip == IPAddress('::ffff:192.0.2.15')
    assert ip.is_ipv4_mapped()
    assert not ip.is_ipv4_compat()


def test_ip_v4_to_ipv4():
    assert IPAddress('192.0.2.15').ipv4() == IPAddress('192.0.2.15')


def test_ip_v4_to_ipv6_compatible():
    assert IPAddress('192.0.2.15').ipv6(ipv4_compatible=True) == IPAddress('::192.0.2.15')
    assert IPAddress('192.0.2.15').ipv6(ipv4_compatible=True).is_ipv4_compat()
    assert IPAddress('192.0.2.15').ipv6(True) == IPAddress('::192.0.2.15')

    ip = IPNetwork('192.0.2.1/23')
    assert ip.ipv4() == IPNetwork('192.0.2.1/23')
    assert ip.ipv6() == IPNetwork('::ffff:192.0.2.1/119')
    assert ip.ipv6(ipv4_compatible=True) == IPNetwork('::192.0.2.1/119')


def test_ip_v6_to_ipv4():
    assert IPNetwork('::ffff:192.0.2.1/119').ipv6(ipv4_compatible=True) == IPNetwork(
        '::192.0.2.1/119'
    )
    assert IPNetwork('::ffff:192.0.2.1/119').ipv4() == IPNetwork('192.0.2.1/23')
    assert IPNetwork('::192.0.2.1/119').ipv4() == IPNetwork('192.0.2.1/23')


def test_ip_v6_to_ipv6():
    assert IPNetwork('::ffff:192.0.2.1/119').ipv6() == IPNetwork('::ffff:192.0.2.1/119')


def test_ipv6_unmappable_to_ipv4_raises_conversion_error():
    import pytest

    from netaddr import AddrConversionError

    # Between the IPv4-compatible range and the IPv4-mapped range.
    with pytest.raises(AddrConversionError):
        IPAddress('::1:0:0').ipv4()
    with pytest.raises(AddrConversionError):
        IPNetwork('::1:0:0/96').ipv4()
    # Mapped/compatible values still convert.
    assert IPAddress('::ffff:c000:201').ipv4() == IPAddress('192.0.2.1')
    assert IPAddress('::c000:201').ipv4() == IPAddress('192.0.2.1')


def test_ipv6_network_shorter_than_96_bits_to_ipv4():
    import pytest

    from netaddr import AddrConversionError

    for network in ('::/0', '::/95', '::ffff:0:0/95'):
        with pytest.raises(AddrConversionError):
            IPNetwork(network).ipv4()
    assert IPNetwork('::/96').ipv4() == IPNetwork('0.0.0.0/0')
