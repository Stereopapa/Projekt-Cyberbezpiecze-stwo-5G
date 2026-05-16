from dataclasses import dataclass
from typing import Union

import ipaddress


@dataclass
class IPv4Addr:
    addr: str
    mask: str | int

    def to_cidr(self) -> str:
        return f"{self.addr}/{self.mask}"

    def __str__(self) -> str:
        return self.to_cidr()


@dataclass
class IPv6Addr:
    addr: str
    prefix: str | int

    def to_cidr(self) -> str:
        return f"{self.addr}/{self.prefix}"

    def __str__(self) -> str:
        return self.to_cidr()


IPLike = Union[IPv4Addr, IPv6Addr, str]


def validate_ip_addr(ip: IPLike) -> bool:
    if isinstance(ip, (IPv4Addr, IPv6Addr)):
        return _is_ip_valid(ip.to_cidr())
    elif isinstance(ip, str):
        return _is_ip_valid(ip)
    else:
        raise TypeError("'ip' is not an object of [IPv4Addr, IPv6Addr, str]")


def _is_ip_valid(ip: str) -> bool:
    try:
        ipaddress.ip_interface(ip)
        return True
    except ValueError:
        return False
