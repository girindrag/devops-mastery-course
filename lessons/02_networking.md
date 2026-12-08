# Track 2: Networking Basics (Days 6–10)

## IP, Loopback & Subnets
- `127.0.0.1` (`localhost`) — your own Mac (loopback)
- Private LAN ranges: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`
- CIDR `/24` means the first 24 bits are the network (`256` total addresses, `254` usable hosts)

## DNS & Name Resolution
```sh
dig +short google.com A     # resolve IPv4 address
dig +short example.com MX   # mail servers
```

## Ports & Connectivity Testing
```sh
nc -zv 127.0.0.1 11434      # test if a TCP port is open (without sending data)
lsof -nP -iTCP -sTCP:LISTEN # list open listening TCP ports on your Mac
```

## HTTP & TLS Debugging
```sh
curl -I https://example.com # headers only
curl -v https://example.com # full DNS + TLS handshake + HTTP headers
```
