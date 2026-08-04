# Request Path Checklist

1. Client resolves the domain through DNS.
2. Client establishes TLS to the public proxy.
3. Proxy validates the host and routes to the application service.
4. Application processes the request under a non-root identity.
5. Application connects to the private database network.
6. Request ID appears in application logs and telemetry.
7. Metrics record status and duration.
8. Public firewall exposes only approved entry ports.
